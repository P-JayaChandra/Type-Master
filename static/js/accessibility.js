/* Keyboard and motion accessibility preferences for the race interface. */
(() => {
  const root = document.documentElement;
  const reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
  function applyMotionPreference() { root.classList.toggle('reduced-motion', Boolean(reduced && reduced.matches)); }
  function announce(message) {
    let region = document.getElementById('race-live-announcer');
    if (!region) { region = document.createElement('div'); region.id = 'race-live-announcer'; region.className = 'sr-only'; region.setAttribute('aria-live', 'polite'); region.setAttribute('aria-atomic', 'true'); document.body.appendChild(region); }
    region.textContent = String(message || '');
  }
  function focusTypingInput() { const field = document.getElementById('typingInput'); if (field && !field.disabled) field.focus(); }
  if (reduced) { applyMotionPreference(); reduced.addEventListener?.('change', applyMotionPreference); }
  document.addEventListener('keydown', event => { if (event.altKey && event.key.toLowerCase() === 't') { event.preventDefault(); focusTypingInput(); } });
  window.TypeMasterAccessibility = Object.freeze({ announce, focusTypingInput, applyMotionPreference });
})();
