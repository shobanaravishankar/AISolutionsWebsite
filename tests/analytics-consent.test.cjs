const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const source = fs.readFileSync(require('node:path').join(__dirname, '../live-site/analytics-consent.js'), 'utf8');

function setup({preference, blockedStorage = false, local = new Map(), session = new Map()} = {}) {
  if (preference !== undefined) local.set('jarvis_analytics', preference);
  const requests = [], listeners = {};
  const element = () => ({hidden:false, dataset:{panel:'idea'}, listeners:{}, addEventListener(event, fn) {this.listeners[event] = fn;}});
  const ids = Object.fromEntries(['analytics-notice','allow-analytics','decline-analytics','privacy-settings'].map(id => [id, element()]));
  const tab = element();
  const storage = data => ({
    getItem(key) {if(blockedStorage) throw new Error('denied'); return data.get(key) ?? null;},
    setItem(key,value) {if(blockedStorage) throw new Error('denied'); data.set(key,value);},
    removeItem(key) {if(blockedStorage) throw new Error('denied'); data.delete(key);}
  });
  vm.runInNewContext(source, {
    document:{getElementById:id=>ids[id],querySelectorAll:()=>[tab],referrer:'https://example.com/private/path?q=secret'},
    localStorage:storage(local),sessionStorage:storage(session),URL,Date,
    crypto:{randomUUID:()=> 'test-only-id'},fetch:async (url, options)=>{requests.push({url,...JSON.parse(options.body)});return {ok:true};},
    window:{addEventListener:(event,fn)=>{listeners[event]=fn;}}
  });
  return {ids,requests,local,session,tab,listeners,click:id=>ids[id].listeners.click()};
}

test('no event before consent; decline persists and removes analytics session', () => {
  const s=setup({session:new Map([['jarvis_visit','old']])});
  assert.equal(s.requests.length,0);
  s.click('decline-analytics');
  s.tab.listeners.click();
  assert.equal(s.ids['analytics-notice'].hidden,true);
  assert.equal(s.local.get('jarvis_analytics'),'no');
  assert.equal(s.session.size,0);
  assert.equal(s.requests.length,0);
  const reload=setup({local:s.local,session:s.session});
  assert.equal(reload.ids['analytics-notice'].hidden,true);
  assert.equal(reload.requests.length,0);
});
test('opt-in sends only existing event fields; preferences can revoke it', () => {
  const s=setup(); s.click('allow-analytics');
  assert.equal(s.requests.length,1);
  assert.equal(s.requests[0].kind,'pageview');
  assert.equal(s.requests[0].referrer,'https://example.com');
  assert.equal(s.requests[0].consent,true);
  s.click('privacy-settings'); assert.equal(s.ids['analytics-notice'].hidden,false);
  s.click('decline-analytics'); s.tab.listeners.click();
  assert.equal(s.requests.length,1);
  assert.equal(s.session.size,0);
});
test('decline still closes notice when browser storage is unavailable', () => {
  const s=setup({blockedStorage:true}); s.click('decline-analytics'); s.tab.listeners.click();
  assert.equal(s.ids['analytics-notice'].hidden,true);
  assert.equal(s.requests.length,0);
});
test('a decline from another tab stops subsequent analytics', () => {
  const s=setup({preference:'yes'}); assert.equal(s.requests.length,1);
  s.local.set('jarvis_analytics','no'); s.listeners.storage({key:'jarvis_analytics'});
  s.tab.listeners.click(); assert.equal(s.requests.length,1); assert.equal(s.session.size,0);
});
test('malformed session storage does not prevent restoring consent', () => {
  const s=setup({preference:'yes',session:new Map([['jarvis_visit','broken json']])});
  assert.equal(s.ids['analytics-notice'].hidden,true); assert.equal(s.requests.length,1);
});
