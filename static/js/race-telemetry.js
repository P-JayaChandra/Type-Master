/* Lightweight client telemetry; never records typed passage contents. */
(() => {
  const samples = [];
  const LIMIT = 600;
  function record(snapshot) {
    if (!snapshot || !Number.isFinite(snapshot.wpm)) return;
    samples.push({ at: Date.now(), wpm: Math.max(0, snapshot.wpm), accuracy: Math.max(0, Math.min(100, snapshot.accuracy || 0)), progress: Math.max(0, Math.min(1, snapshot.progress || 0)) });
    if (samples.length > LIMIT) samples.shift();
  }
  function summary() {
    if (!samples.length) return { count: 0, peakWpm: 0, averageWpm: 0, latest: null };
    const speeds = samples.map(item => item.wpm);
    return { count: samples.length, peakWpm: Math.max(...speeds), averageWpm: speeds.reduce((a,b) => a+b, 0) / speeds.length, latest: { ...samples[samples.length - 1] } };
  }
  function exportSamples() { return JSON.stringify({ version: 1, samples }, null, 2); }
  window.TypeMasterTelemetry = Object.freeze({ record, summary, exportSamples });
})();
