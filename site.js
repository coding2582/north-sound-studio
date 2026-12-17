// North Sound Studio. Menu, depth gauge, route draw-in, the hero sea (the star), booking calendar, forms.
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calm = matchMedia("(prefers-reduced-motion:reduce)").matches, mouse = matchMedia("(hover:hover) and (pointer:fine)").matches;

// menu button and sheet
const mb = $(".burger"), sheet = $("#sheet");
const toggle = o => { mb.setAttribute("aria-expanded", o); mb.textContent = o ? "Close" : "Menu"; sheet.hidden = !o; };
mb.addEventListener("click", () => toggle(sheet.hidden));
sheet.addEventListener("click", e => { if (e.target.closest("a")) toggle(false); });
addEventListener("keydown", e => { if (e.key === "Escape" && !sheet.hidden) { toggle(false); mb.focus(); } });

// depth gauge: 0 fathoms at the top of the page, 15 at the bottom
const gauge = $(".gauge"), gm = $(".gm b");
let gt = false;
function gaugeUpdate() {
  gt = false;
  const max = document.documentElement.scrollHeight - innerHeight, p = max > 0 ? Math.min(1, scrollY / max) : 0;
  gauge.style.setProperty("--gy", Math.round(p * (gauge.clientHeight - 20)) + "px");
  gm.textContent = Math.round(p * 15);
}
addEventListener("scroll", () => { if (!gt) { gt = true; requestAnimationFrame(gaugeUpdate); } }, {passive: true});
addEventListener("resize", gaugeUpdate); gaugeUpdate();

// the dashed route draws itself once
const route = $("#route");
if (route) {
  if (calm || !("IntersectionObserver" in window)) route.classList.add("on");
  else new IntersectionObserver(([e], o) => { if (e.isIntersecting) { route.classList.add("on"); o.disconnect(); } }, {threshold: .25}).observe(route);
}

const rose = $("#rose");
if (rose) { if (calm || !("IntersectionObserver" in window)) rose.classList.add("on"); else new IntersectionObserver(([e], o) => { if (e.isIntersecting) { rose.classList.add("on"); o.disconnect(); } }, {threshold: .6}).observe(rose); }

// ---------- the star: the logo wave as a live swell, a boat riding it, sonar pings, soundings on the seabed ----------
const sea = $("#seaSvg");
if (sea) (function () {
  const NS = "http://www.w3.org/2000/svg", INK = "#e9f0f2", MAG = "#ee5fae", SND = "#7fa9c4", NIGHT = "#0a1424";
  const el = (n, a = {}, p = sea) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); p.appendChild(e); return e; };
  const defs = el("defs");
  const g = el("linearGradient", {id: "wg", x1: 0, y1: 0, x2: 0, y2: 1}, defs);
  el("stop", {offset: "0", "stop-color": "#1b4468"}, g); el("stop", {offset: ".55", "stop-color": "#0f2743"}, g); el("stop", {offset: "1", "stop-color": "#06101f93b2"}, g);
  const water = el("path", {fill: "url(#wg)"});
  const sand = el("rect", {fill: "#0c1626"});
  const contour = el("path", {fill: "none", stroke: SND, "stroke-width": 1, opacity: .4});
  const pings = [0, 1, 2].map(() => el("path", {fill: "none", stroke: MAG, "stroke-width": 1.5, opacity: 0}));
  const seabed = el("line", {stroke: "#d9c88f", "stroke-width": 1.5, "stroke-linecap": "round"});
  const SOUND = [14, 19, 23, 17, 28, 31, 22, 26, 18, 15, 24, 29]; // fathoms, soundings drawn for the picture
  const nums = SOUND.map(n => { const t = el("text", {"font-family": "Public Sans,sans-serif", "font-size": 13, "font-weight": 600, fill: SND, "text-anchor": "middle"}); t.textContent = n; return t; });
  const drop = el("line", {stroke: MAG, "stroke-width": 2, "stroke-dasharray": "2 6", "stroke-linecap": "round"});
  const echo = el("text", {"font-family": "Public Sans,sans-serif", "font-size": 15, "font-weight": 700, fill: MAG, "text-anchor": "middle"});
  const wave = el("path", {fill: "none", stroke: INK, "stroke-width": 3, "stroke-linecap": "round", "stroke-linejoin": "round"});
  const boat = el("g");
  // sailboat, origin at the waterline middle: hull, mast, two sails, magenta pennant
  el("path", {d: "M-34 -2 L34 -2 L25 12 L-25 12 Z", fill: INK}, boat);
  el("path", {d: "M-2 -6 L-2 -62 L-30 -10 Z", fill: NIGHT, stroke: INK, "stroke-width": 2, "stroke-linejoin": "round"}, boat);
  el("path", {d: "M3 -6 L3 -50 L26 -10 Z", fill: NIGHT, stroke: INK, "stroke-width": 2, "stroke-linejoin": "round"}, boat);
  el("path", {d: "M-2 -62 L-2 -70 L14 -66 L-2 -62", fill: MAG, stroke: MAG, "stroke-width": 2, "stroke-linejoin": "round"}, boat);
  const glow = el("radialGradient", {id: "glow"}, defs); el("stop", {offset: "0", "stop-color": "#ffd27a", "stop-opacity": .55}, glow); el("stop", {offset: "1", "stop-color": "#ffd27a", "stop-opacity": 0}, glow);
  el("circle", {cx: -2, cy: -62, r: 12, fill: "url(#glow)"}, boat); el("circle", {cx: -2, cy: -62, r: 2.6, fill: "#ffd27a"}, boat);
  const names = ["Port Gardner Bay", "Possession Sound"].map((n, i) => { const t = el("text", {"font-family": "Source Serif,Georgia,serif", "font-style": "italic", "font-size": 17, fill: SND, opacity: .75, "letter-spacing": 3, "text-anchor": "middle"}); t.textContent = n; return t; });
  let W = 0, H = 0, y0 = 0, yb = 0, A = 0, sc = 1.5;
  const fm = n => Math.round(n);
  function size() {
    W = sea.clientWidth; H = sea.clientHeight; if (!W || !H) return;
    sea.setAttribute("viewBox", `0 0 ${W} ${H}`);
    sc = W < 700 ? 1.5 : W < 1100 ? 1.9 : 2;
    y0 = Math.max(70 * sc + 30, H * .25); yb = H - 46; A = Math.min(40, Math.max(14, H * .07));
    names.forEach((t, i) => { t.setAttribute("x", W * (i ? .78 : .26)); t.setAttribute("y", y0 + (yb - y0) * (i ? .66 : .42)); t.style.display = (W < 700 && i) ? "none" : ""; });
    sand.setAttribute("x", 0); sand.setAttribute("y", yb); sand.setAttribute("width", W); sand.setAttribute("height", H - yb + 2);
    seabed.setAttribute("x1", 0); seabed.setAttribute("x2", W); seabed.setAttribute("y1", yb); seabed.setAttribute("y2", yb);
    nums.forEach((t, i) => { t.setAttribute("x", (i + .5) * W / nums.length); t.setAttribute("y", yb - 10 - (i % 3) * 20); });
    bx = Math.min(Math.max(bx, 60), W - 60);
  }
  // the swell: two big humps like the logo, plus a faster ripple. kick makes it bigger after a tap or a quick mouse.
  let kick = 0;
  const wy = (x, t, k = 1) => y0 + A * (1 + kick) * k * (.62 * Math.sin(x / W * 9.4 + t * .8) + .3 * Math.sin(x / W * 22 - t * 1.25));
  function draw(t) {
    let d = "", step = Math.max(10, W / 44);
    for (let x = 0; x <= W + step; x += step) d += (x ? "L" : "M") + fm(x) + " " + wy(x, t).toFixed(1);
    wave.setAttribute("d", d);
    water.setAttribute("d", d + `L${W} ${yb}L0 ${yb}Z`);
    let q = "";
    for (let i = 0; i < 3; i++) { const off = (yb - y0) * (.2 + i * .24); for (let x = 0; x <= W + step; x += step * 2) q += (x ? "L" : "M") + fm(x) + " " + (wy(x, t - .7 * (i + 1), .7 - i * .15) + off).toFixed(1); }
    contour.setAttribute("d", q);
  }
  let numsCalm = false, lastDraw = 0, bx = 0, tx = 0, boatHold = 0, last = 0, tPing = -9, strong = 0, mouseX = null, lastMX = 0, run = true;
  const slope = (x, t) => Math.atan2(wy(x + 8, t) - wy(x - 8, t), 16);
  function frame(now) {
    if (now - lastDraw < 45) { if (run) requestAnimationFrame(frame); return; }   // about 25 frames a second keeps older phones cool
    lastDraw = now;
    const t = now / 1000, dt = Math.min(.1, t - last); last = t;
    // where the boat is heading
    if (mouse && mouseX !== null) tx = mouseX;
    else if (t > boatHold) tx = W * (.5 + .22 * Math.sin(t * .16));
    bx += (tx - bx) * Math.min(1, dt * (mouse && mouseX !== null ? 2.2 : .9));
    kick *= Math.pow(.35, dt);
    draw(t);
    const by = wy(bx, t) - 3;
    boat.setAttribute("transform", `translate(${bx.toFixed(1)} ${by.toFixed(1)}) rotate(${(slope(bx, t) * 57.3).toFixed(1)}) scale(${sc})`);
    // sonar: a ping leaves the keel every few seconds, a tap makes a strong one
    if (t - tPing > 3.2) { tPing = t; strong = 0; }
    const age = t - tPing, reach = (yb - by) * 1.15 + 60;
    pings.forEach((p, i) => {
      const a = age - i * .22, r = a > 0 ? a * (strong ? 340 : 230) : 0, o = a > 0 ? Math.max(0, .7 - r / reach) : 0;
      if (o > 0) p.setAttribute("d", `M${(bx - r).toFixed(0)} ${by.toFixed(0)}A${r.toFixed(0)} ${r.toFixed(0)} 0 0 0 ${(bx + r).toFixed(0)} ${by.toFixed(0)}`); p.setAttribute("opacity", o.toFixed(2));
    });
    if (age < 2.4 || !numsCalm) { numsCalm = age >= 2.4; nums.forEach((n, i) => {
      const nx = (i + .5) * W / nums.length, ny = +n.getAttribute("y"), dist = Math.hypot(nx - bx, ny - by), hit = Math.abs(dist - age * (strong ? 340 : 230) * 1);
      n.setAttribute("opacity", (hit < 40 && age < 2.2 ? 1 : .55).toString()); n.setAttribute("fill", hit < 40 && age < 2.2 ? MAG : SND);
    }); }
    // the echo sounder under the boat reads the depth at its position
    const idx = Math.min(nums.length - 1, Math.max(0, Math.floor(bx / W * nums.length)));
    drop.setAttribute("x1", bx.toFixed(1)); drop.setAttribute("x2", bx.toFixed(1)); drop.setAttribute("y1", (by + 12 * sc).toFixed(1)); drop.setAttribute("y2", yb);
    echo.setAttribute("x", bx.toFixed(1)); echo.setAttribute("y", yb + 28); echo.textContent = SOUND[idx] + " fm";
    if (run) requestAnimationFrame(frame);
  }
  function still() { const t = 1.4; bx = tx = W * .5; kick = 0; draw(t); const by = wy(bx, t) - 3; boat.setAttribute("transform", `translate(${bx} ${by}) rotate(${(slope(bx, t) * 57.3).toFixed(1)}) scale(${sc})`); drop.setAttribute("x1", bx); drop.setAttribute("x2", bx); drop.setAttribute("y1", by + 12 * sc); drop.setAttribute("y2", yb); echo.setAttribute("x", bx); echo.setAttribute("y", yb + 28); echo.textContent = SOUND[Math.floor(bx / W * nums.length)] + " fm"; nums.forEach(n => n.setAttribute("opacity", .7)); }
  size(); bx = tx = W * .5;
  addEventListener("resize", () => { size(); if (calm) still(); });
  const poke = x => { tx = Math.min(W - 60, Math.max(60, x)); boatHold = performance.now() / 1000 + 6; tPing = performance.now() / 1000; strong = 1; kick = Math.min(1.1, kick + .8); };
  sea.addEventListener("pointerdown", e => { if (!calm) poke(e.clientX - sea.getBoundingClientRect().left); });
  if (mouse && !calm) {
    const hero = $(".hero");
    hero.addEventListener("pointermove", e => { const r = sea.getBoundingClientRect(); mouseX = Math.min(W - 60, Math.max(60, e.clientX - r.left)); kick = Math.min(.7, kick + Math.abs(e.clientX - lastMX) / 900); lastMX = e.clientX; });
    hero.addEventListener("pointerleave", () => { mouseX = null; });
  }
  if (calm) { still(); return; }
  // run only while it is on screen and the tab is open
  new IntersectionObserver(([e]) => { const on = e.isIntersecting && !document.hidden; if (on && !run) { run = true; last = performance.now() / 1000; requestAnimationFrame(frame); } else if (!on) run = false; }).observe(sea);
  document.addEventListener("visibilitychange", () => { if (!document.hidden && !run && sea.getBoundingClientRect().bottom > 0) { run = true; requestAnimationFrame(frame); } else if (document.hidden) run = false; });
  requestAnimationFrame(frame);
})();

// ---------- forms (FormSubmit delivers to the studio inbox, same as the live site) ----------
const EMAIL = "northsoundstudio1@gmail.com", PHONE = "(425) 679-9325";
const contactForm = $("#contactForm");
if (contactForm) {
  const note = $("#formNote"), btn = $("#formSubmitBtn"), lab = $("#formBtnLabel");
  contactForm.addEventListener("submit", e => {
    e.preventDefault();
    if (contactForm.querySelector('[name="_honey"]').value) return;
    btn.disabled = true; lab.textContent = "Sending..."; note.textContent = "One moment..."; note.className = "form-note";
    fetch("https://formsubmit.co/ajax/" + EMAIL, {method: "POST", headers: {Accept: "application/json"}, body: new FormData(contactForm)})
      .then(r => { if (!r.ok) throw 0; return r.json(); })
      .then(() => { lab.textContent = "Sent"; note.textContent = "Message sent. Expect a reply within a day."; note.className = "form-note ok"; contactForm.reset(); setTimeout(() => { lab.textContent = "Send message"; btn.disabled = false; }, 2500); })
      .catch(() => { lab.textContent = "Send message"; note.textContent = "Something went wrong. Email " + EMAIL + " directly instead."; note.className = "form-note err"; btn.disabled = false; });
  });
}

// ---------- booking calendar (ported from the live site; it still sends requests by email through FormSubmit) ----------
(function () {
  const grid = $("#calGrid"); if (!grid) return;
  const monthLbl = $("#calMonth"), prevBtn = $("#calPrev"), nextBtn = $("#calNext"), slotsEl = $("#slots"), dayLbl = $("#slotDay"), hintLbl = $("#slotHint");
  const form = $("#bookForm"), note = $("#bookNote"), btn = $("#bookSubmitBtn"), btnLabel = $("#bookBtnLabel"), timeInp = $("#bookTime");
  const TZ = "America/Los_Angeles", WEEKDAY_HOURS = [9, 10, 11, 13, 14, 15, 16, 17], SAT_HOURS = [10, 11, 12], LEAD_HOURS = 2, WINDOW_DAYS = 60;
  const parts = new Intl.DateTimeFormat("en-US", {timeZone: TZ, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23"}).formatToParts(new Date());
  const part = t => parseInt(parts.find(p => p.type === t).value, 10);
  const today = {y: part("year"), m: part("month"), d: part("day")}, nowHour = part("hour");
  const key = o => o.y * 10000 + o.m * 100 + o.d, utc = o => new Date(Date.UTC(o.y, o.m - 1, o.d));
  const lastDt = new Date(Date.UTC(today.y, today.m - 1, today.d + WINDOW_DAYS)), last = {y: lastDt.getUTCFullYear(), m: lastDt.getUTCMonth() + 1, d: lastDt.getUTCDate()};
  const fmtDay = new Intl.DateTimeFormat("en-US", {timeZone: "UTC", weekday: "long", month: "long", day: "numeric"}), fmtMon = new Intl.DateTimeFormat("en-US", {timeZone: "UTC", month: "long", year: "numeric"});
  const fmtHour = h => (h % 12 === 0 ? 12 : h % 12) + ":00 " + (h < 12 ? "AM" : "PM");
  let viewY = today.y, viewM = today.m, day = null, hour = null;
  function hoursFor(o) {
    const dow = utc(o).getUTCDay(); if (dow === 0) return [];
    let list = dow === 6 ? SAT_HOURS : WEEKDAY_HOURS;
    if (key(o) === key(today)) list = list.filter(h => h >= nowHour + LEAD_HOURS);
    return list;
  }
  const open = o => key(o) >= key(today) && key(o) <= key(last) && hoursFor(o).length > 0;
  function renderMonth() {
    monthLbl.textContent = fmtMon.format(Date.UTC(viewY, viewM - 1, 1));
    prevBtn.disabled = viewY === today.y && viewM === today.m; nextBtn.disabled = viewY === last.y && viewM === last.m;
    const offset = (new Date(Date.UTC(viewY, viewM - 1, 1)).getUTCDay() + 6) % 7, count = new Date(Date.UTC(viewY, viewM, 0)).getUTCDate();
    grid.innerHTML = "";
    for (let i = 0; i < offset; i++) grid.appendChild(document.createElement("span"));
    for (let d = 1; d <= count; d++) {
      const o = {y: viewY, m: viewM, d}, b = document.createElement("button");
      b.type = "button"; b.className = "cal-day" + (key(o) === key(today) ? " today" : ""); b.textContent = d;
      if (!open(o)) b.disabled = true;
      else { b.setAttribute("aria-label", fmtDay.format(utc(o))); b.setAttribute("aria-pressed", day && key(day) === key(o) ? "true" : "false"); b.addEventListener("click", () => { day = o; hour = null; renderMonth(); renderSlots(); }); }
      grid.appendChild(b);
    }
  }
  function renderSlots() {
    slotsEl.innerHTML = "";
    if (!day) { dayLbl.textContent = "Choose a day"; hintLbl.textContent = "Weekdays 9 to 6, Saturday mornings. Sundays off."; const p = document.createElement("p"); p.className = "slots-empty"; p.textContent = "Open times appear once you pick a day on the calendar."; slotsEl.appendChild(p); return; }
    dayLbl.textContent = fmtDay.format(utc(day)); hintLbl.textContent = "Pick a start time. Pacific.";
    hoursFor(day).forEach(h => { const b = document.createElement("button"); b.type = "button"; b.className = "slot"; b.textContent = fmtHour(h); b.setAttribute("aria-pressed", hour === h ? "true" : "false"); b.addEventListener("click", () => { hour = h; setNote("You will get a text or an email to confirm."); renderSlots(); }); slotsEl.appendChild(b); });
  }
  const setNote = (t, k) => { note.textContent = t; note.className = "form-note" + (k ? " " + k : ""); };
  const fail = m => { btnLabel.textContent = "Request this time"; setNote(m, "err"); btn.disabled = false; };
  form.addEventListener("submit", e => {
    e.preventDefault();
    if (form.querySelector('[name="_honey"]').value) return;
    if (!day || hour === null) { setNote("Pick a day and a time first.", "err"); (day ? slotsEl : grid).scrollIntoView({behavior: calm ? "auto" : "smooth", block: "center"}); return; }
    const when = fmtDay.format(utc(day)) + ", " + day.y + " at " + fmtHour(hour) + " Pacific";
    timeInp.value = when; btn.disabled = true; btnLabel.textContent = "Sending..."; setNote("One moment...");
    fetch("https://formsubmit.co/ajax/" + EMAIL, {method: "POST", headers: {Accept: "application/json"}, body: new FormData(form)})
      .then(r => { if (!r.ok) throw 0; return r.json(); })
      .then(() => { btnLabel.textContent = "Requested"; setNote("Requested " + when + ". Watch for a confirmation today.", "ok"); form.reset(); day = null; hour = null; renderMonth(); renderSlots(); setTimeout(() => { btnLabel.textContent = "Request this time"; btn.disabled = false; }, 2500); })
      .catch(() => fail("Something went wrong. Call " + PHONE + " instead."));
  });
  prevBtn.addEventListener("click", () => { viewM--; if (viewM < 1) { viewM = 12; viewY--; } renderMonth(); });
  nextBtn.addEventListener("click", () => { viewM++; if (viewM > 12) { viewM = 1; viewY++; } renderMonth(); });
  renderMonth(); renderSlots();
})();
