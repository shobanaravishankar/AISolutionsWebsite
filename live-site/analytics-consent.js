/* Optional analytics is independent of the retired chat UI (agent.js). */
(() => {
  'use strict';
  const notice = document.getElementById('analytics-notice');
  if (!notice) return;
  const preferenceKey = 'jarvis_analytics';
  const visitKey = 'jarvis_visit';
  let enabled = false;
  let visit;
  let pageRecorded = false;
  const readPreference = () => {
    try { return localStorage.getItem(preferenceKey); } catch { return null; }
  };
  function clearVisit() {
    visit = undefined;
    try { sessionStorage.removeItem(visitKey); } catch { /* Storage may be unavailable. */ }
  }
  function restorePreference() {
    const preference = readPreference();
    enabled = preference === 'yes';
    notice.hidden = preference === 'yes' || preference === 'no';
    if (!enabled) clearVisit();
  }
  function ensureVisit() {
    if (visit) return visit;
    let saved;
    try { saved = JSON.parse(sessionStorage.getItem(visitKey) || 'null'); } catch {}
    if (!saved || typeof saved.id !== 'string' || !Number.isFinite(saved.created) ||
        Date.now() - saved.created > 30 * 60 * 1000) {
      saved = { id: crypto.randomUUID(), created: Date.now() };
    }
    visit = saved;
    try { sessionStorage.setItem(visitKey, JSON.stringify(saved)); } catch {}
    return visit;
  }
  async function record(kind, value = '') {
    if (!enabled) return;
    let referrer = '';
    try { referrer = new URL(document.referrer).origin; } catch {}
    try {
      await fetch('/api/event', {
        method: 'POST', credentials: 'same-origin',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ id: crypto.randomUUID(), session: ensureVisit().id,
          kind, value, referrer, consent: true })
      });
    } catch { /* Analytics failure must not affect the website. */ }
  }
  function pageView() {
    if (enabled && !pageRecorded) { pageRecorded = true; record('pageview'); }
  }
  function choose(allow) {
    enabled = allow;
    try { localStorage.setItem(preferenceKey, allow ? 'yes' : 'no'); } catch {}
    if (!allow) clearVisit();
    notice.hidden = true;
    pageView();
  }
  document.getElementById('decline-analytics')?.addEventListener('click', () => choose(false));
  document.getElementById('allow-analytics')?.addEventListener('click', () => choose(true));
  document.getElementById('privacy-settings')?.addEventListener('click', () => { notice.hidden = false; });
  document.querySelectorAll('[role="tab"]').forEach(tab =>
    tab.addEventListener('click', () => record('section', tab.dataset.panel || '')));
  window.addEventListener('storage', event => {
    if (event.key === preferenceKey || event.key === null) { restorePreference(); pageView(); }
  });
  restorePreference();
  pageView();
})();
