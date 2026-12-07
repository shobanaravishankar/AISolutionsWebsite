/* Shared, same-browser conversation persistence. Never stores credentials or audio. */
(function (root) {
  'use strict';
  class AgentSessionStore {
    constructor({agentId, storage, scope = 'website', uuid = () => crypto.randomUUID()}) {
      this.storage = storage; this.uuid = uuid; this.agentId = agentId;
      this.key = `shared-agent-chat:v1:${encodeURIComponent(scope)}:${encodeURIComponent(agentId)}`;
      this.error = ''; this.restored = false;
      this.state = this.fresh();
      try {
        const raw = storage?.getItem(this.key);
        if (raw) {
          const saved = JSON.parse(raw);
          if (saved.version !== 1 || saved.agentId !== agentId || typeof saved.id !== 'string' ||
              !Array.isArray(saved.turns) || !saved.turns.every(t => t && typeof t.id === 'string' &&
                ['user','assistant','notice'].includes(t.role) && typeof t.text === 'string')) throw new Error('Invalid saved conversation');
          this.state = {...this.fresh(), ...saved}; this.restored = true;
          if (saved.pending) {
            this.state.pending = false;
            this.state.turns.push({id: uuid(), role: 'notice', text: 'The previous reply was interrupted. Its completion is unknown; it has not been sent again.'});
            this.save();
          }
        }
      } catch { this.error = 'Saved conversation could not be restored. It has not been overwritten.'; this.blocked = true; }
    }
    fresh() { return {version: 1, agentId: this.agentId, id: this.uuid(), turns: [], draft: '', open: false, scroll: 0, pending: false}; }
    save() {
      if (this.blocked) return false;
      try {
        if (!this.storage) throw new Error('No storage');
        this.storage.setItem(this.key, JSON.stringify(this.state)); this.error = ''; return true;
      } catch { this.error = 'This conversation could not be saved on this browser. Keep this page open to retain the current messages.'; return false; }
    }
    append(role, text) { const turn = {id: this.uuid(), role, text}; this.state.turns.push(turn); this.save(); return turn; }
    update(id, text) { const turn = this.state.turns.find(t => t.id === id); if (turn) { turn.text = text; this.save(); } }
    remove(id) { this.state.turns = this.state.turns.filter(t => t.id !== id); this.save(); }
    change(values) { Object.assign(this.state, values); return this.save(); }
    reset() { this.blocked = false; this.state = this.fresh(); this.save(); return this.state.id; }
  }
  root.AgentSessionStore = AgentSessionStore;
  if (typeof module !== 'undefined') module.exports = {AgentSessionStore};
})(typeof window !== 'undefined' ? window : globalThis);
