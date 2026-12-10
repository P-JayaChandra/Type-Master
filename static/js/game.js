const $ = (id) => document.getElementById(id);

const passages = {
  easy: [
    "fast cars race down the road while the bright lights shine",
    "practice every day and your typing skills will get better",
    "the blue car is ready to cross the finish line first",
    "keep your focus and type each word with care"
  ],
  medium: [
    "A focused driver knows that accuracy is just as important as speed.",
    "The neon lights flash as four racing machines approach the starting line.",
    "Quick fingers and a calm mind can turn a close race into victory.",
    "Every correct character moves your machine closer to the finish."
  ],
  hard: [
    "Precision beats panic; maintain your rhythm, correct errors, and accelerate toward victory!",
    "Beyond the glowing skyline, four challengers compete for the ultimate keyboard-racing crown.",
    "A champion balances velocity, consistency, punctuation, and flawless execution under pressure."
  ]
};

let state = {
  active: false, finished: false, text: "", startedAt: 0, elapsed: 0,
  errors: 0, totalTyped: 0, ai: [0, 0, 0], aiRates: [0.00155, 0.00128, 0.00105],
  playerProgress: 0, timerId: null, sound: true, lastResult: null
};

function chooseText() {
  const list = passages[$("difficulty").value];
  return list[Math.floor(Math.random() * list.length)];
}
function renderPrompt() {
  const typed = $("typingInput").value;
  $("promptBox").innerHTML = "";
  [...state.text].forEach((char, i) => {
    const span = document.createElement("span");
    span.className = "char";
    span.textContent = char;
    if (i < typed.length) span.classList.add(typed[i] === char ? "correct" : "incorrect");
    else if (i === typed.length && state.active) span.classList.add("current");
    $("promptBox").appendChild(span);
  });
}
function setStatus(text) { $("raceStatus").textContent = text; }
function beep(freq=440, duration=.07) {
  if (!state.sound) return;
  try {
    const ctx = new (window.AudioContext || window.webkitAudioContext)();
    const osc = ctx.createOscillator(), gain = ctx.createGain();
    osc.frequency.value = freq; osc.type = "sine"; gain.gain.value = .035;
    osc.connect(gain); gain.connect(ctx.destination); osc.start(); gain.gain.exponentialRampToValueAtTime(.001, ctx.currentTime + duration);
    osc.stop(ctx.currentTime + duration); osc.onended = () => ctx.close();
  } catch (_) {}
}
async function startRace() {
  if (state.active) return;
  clearInterval(state.timerId);
  state = {...state, active:false, finished:false, text:chooseText(), startedAt:0, elapsed:0, errors:0, totalTyped:0, ai:[0,0,0], playerProgress:0};
  try {
    const promptResponse = await fetch(`/api/prompt?difficulty=${encodeURIComponent($("difficulty").value)}`);
    if (promptResponse.ok) { const promptData = await promptResponse.json(); if (promptData.prompt) state.text = promptData.prompt; }
  } catch (_) { /* Local fallback prompts remain available. */ }
  $("typingInput").value = "";
  $("typingInput").disabled = true;
  $("startBtn").disabled = true;
  $("startBtn").innerHTML = "GET READY...";
  $("countdown").classList.add("show");
  let count = 3;
  $("countdown").textContent = count;
  setStatus("ENGINES STARTING");
  renderPrompt();
  const countdownTimer = setInterval(() => {
    count--;
    if (count > 0) { $("countdown").textContent = count; beep(350 + count*100); }
    else {
      clearInterval(countdownTimer);
      $("countdown").textContent = "GO!";
      beep(880,.18);
      setTimeout(() => {
        $("countdown").classList.remove("show");
        state.active = true; state.startedAt = Date.now();
        $("typingInput").disabled = false;
        $("typingInput").focus();
        $("startBtn").innerHTML = "RACE IN PROGRESS";
        $("inputHint").textContent = "Type the text above as quickly and accurately as you can";
        setStatus("RACE IN PROGRESS");
        state.timerId = setInterval(tick, 100);
      }, 450);
    }
  }, 750);
}
function tick() {
  if (!state.active) return;
  state.elapsed = (Date.now() - state.startedAt) / 1000;
  const typed = $("typingInput").value;
  const correct = [...typed].filter((c,i) => c === state.text[i]).length;
  const wpm = state.elapsed > 0 ? Math.round((correct / 5) / (state.elapsed / 60)) : 0;
  const accuracy = typed.length ? Math.round(correct / typed.length * 100) : 100;
  state.playerProgress = Math.min(1, correct / state.text.length);
  state.ai = state.ai.map((p,i) => Math.min(1, p + state.aiRates[i] * (0.8 + Math.random()*.45)));
  updateCars();
  $("wpm").innerHTML = `${wpm} <small>WPM</small>`;
  $("accuracy").innerHTML = `${accuracy}<small>%</small>`;
  $("timer").textContent = formatTime(state.elapsed);
  $("position").innerHTML = `${getPlace()} <small>/ 4</small>`;
  if (typed.length >= state.text.length || state.ai.some(p => p >= 1)) finishRace();
}
function getPlace() {
  const all = [state.playerProgress, ...state.ai].sort((a,b)=>b-a);
  return all.indexOf(state.playerProgress) + 1;
}
function updateCars() {
  const progress = [state.playerProgress, ...state.ai];
  ["car-player","car-ai1","car-ai2","car-ai3"].forEach((id,i) => {
    $(id).style.left = `${Math.min(88, progress[i] * 88)}%`;
  });
}
function formatTime(seconds) {
  const m = Math.floor(seconds/60).toString().padStart(2,"0");
  const s = Math.floor(seconds%60).toString().padStart(2,"0");
  return `${m}:${s}`;
}
function finishRace() {
  if (state.finished) return;
  state.finished = true; state.active = false;
  clearInterval(state.timerId);
  $("typingInput").disabled = true;
  const typed = $("typingInput").value;
  const correct = [...typed].filter((c,i)=>c===state.text[i]).length;
  const accuracy = typed.length ? Math.round(correct/typed.length*100) : 100;
  const wpm = state.elapsed > 0 ? Math.round((correct/5)/(state.elapsed/60)) : 0;
  const place = getPlace();
  state.lastResult = {wpm, accuracy, place, duration:state.elapsed};
  $("resultTitle").textContent = place === 1 ? "CHAMPION!" : place === 2 ? "PODIUM FINISH!" : "RACE COMPLETE";
  $("resultMessage").textContent = place === 1 ? "Incredible driving. You took the checkered flag!" : `You finished in position ${place}. Ready for another lap?`;
  $("resultWpm").textContent = wpm;
  $("resultAccuracy").textContent = `${accuracy}%`;
  $("resultPlace").textContent = ["","1st","2nd","3rd","4th"][place];
  $("resultModal").classList.remove("hidden");
  $("startBtn").disabled = false; $("startBtn").innerHTML = "▶ RACE AGAIN";
  $("inputHint").textContent = "Race finished — check your results";
  setStatus("FINISH LINE CROSSED");
  beep(place===1?900:550,.25);
}
$("typingInput").addEventListener("input", () => {
  if (!state.active) return;
  const input = $("typingInput").value;
  if (input.length > state.text.length) $("typingInput").value = input.slice(0,state.text.length);
  state.totalTyped = input.length;
  state.errors = [...input].filter((c,i)=>c!==state.text[i]).length;
  renderPrompt();
  if (input.length) beep(220 + Math.random()*120,.025);
  if (input.length >= state.text.length) tick();
});
$("startBtn").addEventListener("click", startRace);
$("resetBtn").addEventListener("click", () => {
  clearInterval(state.timerId); state.active=false; state.finished=false;
  $("typingInput").value=""; $("typingInput").disabled=true;
  $("startBtn").disabled=false; $("startBtn").innerHTML="▶ START RACE";
  $("inputHint").textContent="Press Start Race to begin";
  $("wpm").innerHTML='0 <small>WPM</small>'; $("accuracy").innerHTML='100<small>%</small>';
  $("timer").textContent="00:00"; $("position").innerHTML='— <small>/ 4</small>';
  ["car-player","car-ai1","car-ai2","car-ai3"].forEach(id=>$(id).style.left="0%");
  $("promptBox").innerHTML='<span class="placeholder-prompt">Your race text will appear here. Hit start when you are ready.</span>';
  setStatus("READY TO RACE");
});
$("difficulty").addEventListener("change", () => { if (!state.active) $("resetBtn").click(); });
$("soundToggle").addEventListener("click", () => {
  state.sound=!state.sound;
  $("soundToggle").innerHTML = state.sound ? '♫ <span>Sound on</span>' : '♫ <span>Sound off</span>';
});
$("saveResultBtn").addEventListener("click", async () => {
  if (!state.lastResult) return;
  const payload = {...state.lastResult, name:$("playerName").value.trim() || "Player"};
  try {
    await fetch("/api/results",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
    await loadLeaderboard();
  } catch(e) { console.error(e); }
  $("resultModal").classList.add("hidden");
  $("resetBtn").click();
});
$("closeModalBtn").addEventListener("click", () => $("resultModal").classList.add("hidden"));
async function loadLeaderboard() {
  try {
    const res=await fetch("/api/leaderboard"); const rows=await res.json();
    $("leaderboard").innerHTML = rows.length ? rows.map((r,i)=>`<div class="leader-row"><span class="rank">${String(i+1).padStart(2,"0")}</span><span class="leader-name">${escapeHtml(r.player_name)}<span class="leader-sub">PERSONAL BEST</span></span><span class="leader-score">${r.best_wpm} WPM</span></div>`).join("") : '<div class="leader-empty">Complete a race to enter the leaderboard.</div>';
  } catch(e) { $("leaderboard").innerHTML='<div class="leader-empty">Leaderboard unavailable.</div>'; }
}
function escapeHtml(value) { return String(value).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
loadLeaderboard();
