// Nash healthcare concept: work sample by Ron Green.
(() => {
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const phone = matchMedia("(max-width: 760px)").matches;
  const DPR = Math.min(window.devicePixelRatio || 1, 2);

  /* ---------- hero: Flow footage, with a light-trail canvas until it arrives ---------- */
  const hero = document.querySelector(".hero");
  const video = hero.querySelector(".hero-video");
  const trails = hero.querySelector(".hero-trails");
  const heroBase = "assets/hero/nash-rx-hero-" + (phone ? "mobile" : "desktop");

  if (!reduced) {
    video.src = heroBase + "-loop.mp4";
    video.poster = heroBase + ".webp";
    video.addEventListener("playing", () => hero.classList.add("has-video"), { once: true });
    video.play().catch(() => {});
  } else {
    const still = new Image();
    still.onload = () => { video.poster = still.src; hero.classList.add("has-video"); };
    still.src = heroBase + ".webp";
  }

  // Placeholder: long-exposure light trails drawn on canvas, stopped when offscreen.
  const ctx = trails.getContext("2d");
  let W = 0, H = 0, streaks = [], heroVisible = true, raf = 0;
  const palette = ["rgba(64,224,208,", "rgba(45,123,255,", "rgba(229,237,246,", "rgba(90,116,152,"];
  function sizeTrails() {
    W = trails.clientWidth; H = trails.clientHeight;
    trails.width = W * DPR; trails.height = H * DPR; ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
    const n = Math.round(W / 14);
    streaks = Array.from({ length: n }, () => newStreak(true));
  }
  function newStreak(anywhere) {
    const lane = Math.random();
    return {
      x: anywhere ? Math.random() * W : -Math.random() * W * 0.5,
      y: H * (0.42 + lane * 0.5) + (Math.random() - 0.5) * 18,
      len: 120 + Math.random() * 420,
      v: 2 + lane * 9 + Math.random() * 3,
      w: 0.6 + lane * 2.4,
      c: palette[(Math.random() * palette.length) | 0],
      a: 0.18 + Math.random() * 0.5,
    };
  }
  function drawTrails() {
    ctx.clearRect(0, 0, W, H);
    for (const s of streaks) {
      const g = ctx.createLinearGradient(s.x - s.len, 0, s.x, 0);
      g.addColorStop(0, s.c + "0)"); g.addColorStop(1, s.c + s.a + ")");
      ctx.strokeStyle = g; ctx.lineWidth = s.w; ctx.lineCap = "round";
      ctx.beginPath(); ctx.moveTo(s.x - s.len, s.y); ctx.lineTo(s.x, s.y); ctx.stroke();
      if (!reduced) { s.x += s.v; if (s.x - s.len > W) Object.assign(s, newStreak(false)); }
    }
  }
  function loopTrails() {
    if (hero.classList.contains("has-video")) return;
    drawTrails();
    if (!reduced && heroVisible && !document.hidden) raf = requestAnimationFrame(loopTrails);
  }
  sizeTrails(); loopTrails();
  addEventListener("resize", () => { sizeTrails(); if (reduced) drawTrails(); });
  new IntersectionObserver(([e]) => {
    heroVisible = e.isIntersecting;
    if (heroVisible) { cancelAnimationFrame(raf); loopTrails(); }
    if (video.src) heroVisible ? video.play().catch(() => {}) : video.pause();
  }).observe(hero);
  document.addEventListener("visibilitychange", () => { if (!document.hidden) { cancelAnimationFrame(raf); loopTrails(); } });

  // Live temperature on the instrument strip (sample data)
  const live = document.querySelector(".live-temp");
  if (!reduced) setInterval(() => { live.textContent = (4.0 + Math.round(Math.random() * 2) / 10).toFixed(1); }, 2400);

  /* ---------- custody chain: Blender turntable scrubbed by scroll ---------- */
  const FRAMES = 72;
  const custody = document.querySelector(".custody-body");
  const stage = document.querySelector(".stage");
  const canvas = document.querySelector(".case-canvas");
  const cctx = canvas.getContext("2d");
  const steps = [...document.querySelectorAll(".step")];
  const tempEl = document.querySelector(".temp-value");
  const marker = document.querySelector(".band-marker");
  const dir = phone ? "-600" : "";
  const pad = (n) => String(n).padStart(3, "0");
  const neutral = [], acted = [];
  let frame = 36, actedMix = 0, actedTarget = 0, state = "ok", active = -1, stageVisible = false, craf = 0;

  function load(list, name, i) {
    const img = new Image(); img.decoding = "async";
    img.src = `assets/case/${name}${dir}/${pad(i)}.webp`;
    img.onload = () => { list[i] = img; if (i === frame) draw(); };
  }
  // Poster frame first, then the rest when the browser is idle.
  load(neutral, "neutral", 36);
  const idle = window.requestIdleCallback || ((f) => setTimeout(f, 200));
  idle(() => {
    for (let i = 1; i <= FRAMES; i++) if (i !== 36) load(neutral, "neutral", i);
    for (let i = 1; i <= FRAMES; i++) load(acted, "acted", i);
  });

  function nearest(list, i) {
    for (let d = 0; d < FRAMES; d++) { if (list[i - d]) return list[i - d]; if (list[i + d]) return list[i + d]; }
    return null;
  }
  function draw() {
    const a = nearest(neutral, frame); if (!a) return;
    cctx.clearRect(0, 0, canvas.width, canvas.height);
    cctx.globalAlpha = 1; cctx.drawImage(a, 0, 0, canvas.width, canvas.height);
    const b = actedMix > 0.01 && acted[frame];
    if (b) { cctx.globalAlpha = actedMix; cctx.drawImage(b, 0, 0, canvas.width, canvas.height); cctx.globalAlpha = 1; }
    stage.classList.add("is-ready");
  }

  function onScroll() {
    const r = custody.getBoundingClientRect();
    const p = Math.min(1, Math.max(0, (innerHeight * 0.5 - r.top) / (r.height - innerHeight * 0.5)));
    const f = 1 + Math.round(p * (FRAMES - 1));
    if (f !== frame) { frame = f; draw(); }
  }

  function setTemp(t) {
    const from = parseFloat(tempEl.textContent), to = parseFloat(t);
    marker.style.setProperty("--t", (to / 12) * 100 + "%");
    if (reduced) { tempEl.textContent = to.toFixed(1); return; }
    const t0 = performance.now();
    const tick = (now) => {
      const k = Math.min(1, (now - t0) / 600), e = 1 - Math.pow(1 - k, 5);
      tempEl.textContent = (from + (to - from) * e).toFixed(1);
      if (k < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  const fx = document.getElementById("jolt-split");
  const joltFx = {
    red: [fx.querySelector('feOffset[result="redShape"]')], blue: [fx.querySelector('feOffset[result="blueShape"]')],
    redFlood: fx.querySelector(".jolt-red"), blueFlood: fx.querySelector(".jolt-blue"), haloFlood: fx.querySelector(".jolt-halo"),
  };
  function jolt() {
    custody.classList.remove("is-jolting"); void custody.offsetWidth;
    custody.classList.add("is-jolting");
    // Drive the #jolt-split filter: the split and halo start full and ease out (easeOutQuint) over 550ms.
    // Reduced motion: no split, the halo holds briefly instead.
    const t0 = performance.now(), D = 550;
    const ease = (t) => 1 - Math.pow(1 - t, 5);
    const tick = (now) => {
      const t = Math.min(1, (now - t0) / D), k = reduced ? (t < 1 ? 1 : 0) : 1 - ease(t);
      joltFx.red.forEach((n) => { n.setAttribute("dx", (3 * k).toFixed(2)); });
      joltFx.blue.forEach((n) => { n.setAttribute("dx", (-3 * k).toFixed(2)); });
      joltFx.redFlood.setAttribute("flood-opacity", reduced ? 0 : (0.85 * k).toFixed(3));
      joltFx.blueFlood.setAttribute("flood-opacity", reduced ? 0 : (0.85 * k).toFixed(3));
      joltFx.haloFlood.setAttribute("flood-opacity", ((reduced ? 0.5 : 0.55) * k).toFixed(3));
      if (t < 1) requestAnimationFrame(tick); else custody.classList.remove("is-jolting");
    };
    requestAnimationFrame(tick);
    if (!reduced && navigator.vibrate && navigator.userActivation?.hasBeenActive) navigator.vibrate(10);
  }

  function activate(i) {
    if (i === active) return;
    active = i;
    steps.forEach((s, k) => s.classList.toggle("is-active", k === i));
    const s = steps[i];
    const next = s.dataset.state;
    if (next === "nash" && state !== "nash") jolt();
    state = next; stage.dataset.state = next;
    actedTarget = next === "nash" ? 1 : 0;
    setTemp(s.dataset.temp);
    animateMix();
  }

  function animateMix() {
    cancelAnimationFrame(craf);
    const step = () => {
      actedMix += (actedTarget - actedMix) * (reduced ? 1 : 0.18);
      if (Math.abs(actedTarget - actedMix) < 0.01) actedMix = actedTarget;
      draw();
      if (actedMix !== actedTarget) craf = requestAnimationFrame(step);
    };
    craf = requestAnimationFrame(step);
  }

  const io = new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) activate(steps.indexOf(e.target));
  }, { rootMargin: "-45% 0px -45% 0px" });
  steps.forEach((s) => io.observe(s));

  new IntersectionObserver(([e]) => { stageVisible = e.isIntersecting; }).observe(custody);
  addEventListener("scroll", () => { if (stageVisible) onScroll(); }, { passive: true });
  activate(0); onScroll();
})();
