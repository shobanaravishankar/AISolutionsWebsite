/* Reviewed adapters own capture, transport and playback; this controller owns their lifecycle. */
(function(root){
'use strict';
class SharedAgentVoice {
 constructor({agentId,conversationId,factory,onState,onTranscript}) {
  Object.assign(this,{agentId,conversationId,factory,onState,onTranscript});
  this.epoch=0;this.adapter=null;this.cancelled=new Set();this.currentTurn=null;this.state='idle';
  this.connectingTask=null;this.stoppingTask=null;this.releaseTask=null;this.cleanupFailed=false;
 }
 setState(state,detail=''){this.state=state;this.onState?.(state,detail);}
 async cleanup(){
  if(this.releaseTask)return this.releaseTask;
  const adapter=this.adapter;this.adapter=null;if(!adapter)return;
  const task=Promise.resolve().then(()=>adapter.stop()).catch(()=>{
   this.cleanupFailed=true;
   this.setState('error','Voice cleanup could not be confirmed. Check browser microphone controls and reload before retrying voice.');
  });
  this.releaseTask=task;await task;if(this.releaseTask===task)this.releaseTask=null;
 }
 async start(){
  if(this.adapter||this.connectingTask||this.stoppingTask||this.releaseTask||this.cleanupFailed)return;
  if(!this.factory){this.setState('unavailable','Voice is not connected for this agent yet. You can keep typing.');return;}
  const epoch=++this.epoch,id=this.conversationId();this.setState('connecting','Connecting voice...');
  const task=(async()=>{
   try{
    const adapter=await this.factory({agentId:this.agentId,conversationId:id});this.adapter=adapter;
    if(epoch!==this.epoch)return;
    if(!adapter||typeof adapter.start!=='function'||typeof adapter.stop!=='function'||typeof adapter.interrupt!=='function')throw new Error('Incomplete adapter');
    this.cancelled.clear();this.currentTurn=null;
    await adapter.start(event=>{
     if(epoch!==this.epoch||id!==this.conversationId()||event?.conversationId!==id)return;
     if(event.turnId&&this.cancelled.has(event.turnId))return;
     if(event.turnId)this.currentTurn=event.turnId;
     if(event.type==='state'&&event.state==='error'){this.stop(event.detail||'Voice stopped after an error. You can keep typing.');return;}
     if(event.type==='state'&&['listening','thinking','speaking','paused'].includes(event.state))this.setState(event.state,event.detail||'');
     if(event.type==='transcript'&&event.final===true&&typeof event.text==='string'&&['user','assistant'].includes(event.role)&&typeof event.turnId==='string')this.onTranscript?.(event);
    });
   }catch{
    if(epoch===this.epoch){++this.epoch;this.setState('error','Voice could not connect. You can keep typing.');}
    if(!this.stoppingTask)await this.cleanup();
   }
  })();
  this.connectingTask=task;await task;if(this.connectingTask===task)this.connectingTask=null;
 }
 interrupt(){
  if(!this.adapter||this.stoppingTask)return;
  if(this.currentTurn)this.cancelled.add(this.currentTurn);const epoch=this.epoch;
  try{const result=this.adapter.interrupt(this.currentTurn);Promise.resolve(result).catch(()=>{if(epoch===this.epoch)this.stop('Voice stopped; interruption could not be confirmed.');});this.setState('paused','Reply interrupted. Voice remains connected.');}
  catch{this.stop('Voice stopped; interruption could not be confirmed.');}
 }
 stop(detail='Voice off. You can keep typing.'){
  if(this.stoppingTask)return this.stoppingTask;
  ++this.epoch;this.currentTurn=null;
  if(!this.adapter&&!this.connectingTask&&!this.releaseTask){if(!this.cleanupFailed)this.setState('idle',detail);return Promise.resolve();}
  this.setState('stopping','Ending voice... Typing is available.');
  const task=(async()=>{
   // An acquired adapter must be canceled before awaiting start; start may settle only on stop.
   if(this.adapter)await this.cleanup();
   await this.connectingTask;
   // A factory canceled before acquisition may have produced its adapter while we waited.
   await this.cleanup();
   if(!this.cleanupFailed)this.setState('idle',detail);
  })();
  this.stoppingTask=task;task.finally(()=>{if(this.stoppingTask===task)this.stoppingTask=null;});return task;
 }
}
root.SharedAgentVoice=SharedAgentVoice;if(typeof module!=='undefined')module.exports={SharedAgentVoice};
})(typeof window!=='undefined'?window:globalThis);
