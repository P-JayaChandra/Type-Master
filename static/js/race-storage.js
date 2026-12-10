/* Versioned local preferences with defensive parsing and migration. */
(() => {
  const KEY = 'typemaster.preferences';
  const DEFAULTS = Object.freeze({ sound: true, preferredDifficulty: 'medium', displayName: 'Player', showHints: true, version: 2 });
  function read() {
    try {
      const raw = localStorage.getItem(KEY);
      if (!raw) return { ...DEFAULTS };
      const value = JSON.parse(raw);
      if (!value || typeof value !== 'object' || Array.isArray(value)) return { ...DEFAULTS };
      return { ...DEFAULTS, ...value, version: 2 };
    } catch (_) { return { ...DEFAULTS }; }
  }
  function write(patch) {
    const current = read();
    const next = { ...current, ...patch, version: 2 };
    if (!['easy', 'medium', 'hard'].includes(next.preferredDifficulty)) next.preferredDifficulty = 'medium';
    next.displayName = String(next.displayName || 'Player').trim().slice(0, 18) || 'Player';
    try { localStorage.setItem(KEY, JSON.stringify(next)); return true; } catch (_) { return false; }
  }
  function reset() { try { localStorage.removeItem(KEY); } catch (_) {} return { ...DEFAULTS }; }
  window.TypeMasterStorage = Object.freeze({ read, write, reset });
})();
