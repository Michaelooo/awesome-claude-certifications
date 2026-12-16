// 答题页：设置 → 作答 → 批改成绩单。
// 进行中的考试存 sessionStorage，上一次成绩和设置存 localStorage，只存在这台浏览器里。
import { exams, byId, scaled, PASS, limitMinutes, repo } from "./data/meta.js";
import { praiseFor, streakPraise, comebackFor, verdictLine, agentPrompt, ui } from "./data/copy.js";

const $ = (selector, root = document) => root.querySelector(selector);
const L = ["A", "B", "C", "D"];
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const esc = (text) => String(text).replace(/[&<>"]/g, (c) => `&#${c.charCodeAt(0)};`);
const pad = (n) => String(n).padStart(2, "0");
const clock = (sec) => `${pad(Math.floor(sec / 60))}:${pad(Math.floor(sec % 60))}`;
const day = (ts) => new Date(ts).toLocaleDateString("zh-CN", { year: "numeric", month: "2-digit", day: "2-digit" });

const store = {
  get(area, key) { try { return JSON.parse(window[area].getItem(key)); } catch { return null; } },
  set(area, key, value) { try { window[area].setItem(key, JSON.stringify(value)); } catch { /* 隐私模式下存不了，考试照常进行 */ } },
  del(area, key) { try { window[area].removeItem(key); } catch { /* 同上 */ } },
};
const sessionKey = (id) => `sheet:session:${id}`;
const lastKey = (id) => `sheet:last:${id}`;
const prefsKey = (id) => `sheet:prefs:${id}`;

const svg = (cls, d) => `<svg class="${cls}" viewBox="0 0 32 32" aria-hidden="true"><path d="${d}"/></svg>`;
const TICK = svg("mark", "M5 19c3 .6 5.6 3.2 7.6 7.4C16.4 18 22 10.6 28 5.6");
const CROSS = svg("mark", "M7.5 6.5l18 19.5M26 6L7 26.5");
const COPY = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="8.5" y="8.5" width="11" height="11" rx="1.5"/><path d="M15.5 8.5V6A1.5 1.5 0 0 0 14 4.5H6A1.5 1.5 0 0 0 4.5 6v8A1.5 1.5 0 0 0 6 15.5h2.5"/></svg>';
const FLAG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 21V4m0 1.5h11.5L15 9.5l2.5 4H6"/></svg>';
const RING = '<svg class="ring" viewBox="0 0 220 96" aria-hidden="true"><path d="M184 16C134 4 36 8 18 40c-14 25 30 46 94 46 62 0 96-20 90-46-4-17-32-28-66-31"/></svg>';

const app = $("#app");
const topdyn = $("#topdyn");
const tools = $("#tools");
const dlg = $("#dlg");
const siteName = "Claude 认证模拟答题卡";
const params = new URLSearchParams(location.search);
let id = "";
let exam = null;
let data = [];
let byN = {};
let prefs = {};
let S = null;
let timer = 0;

const answered = () => Object.keys(S.ans).length;
const elapsed = () => S.elapsed + (Date.now() - S.at) / 1000;
const picks = (x) => [["all", `全部 ${x.count} 题`], ...(x.count > 10 ? [[10, "随机 10 题"]] : []), ...(x.count >= 28 ? [[20, "随机 20 题"]] : [])];

function save() {
  S.elapsed = elapsed();
  S.at = Date.now();
  store.set("sessionStorage", sessionKey(id), S);
}

function sample(list, k) {
  const a = list.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a.slice(0, k);
}

async function init() {
  id = params.get("e");
  exam = byId[id];
  if (!exam) return picker();
  data = (await import(`./data/q-${id}.js`)).default;
  byN = Object.fromEntries(data.map((q) => [q[0], q]));
  prefs = store.get("localStorage", prefsKey(id)) || {};
  S = store.get("sessionStorage", sessionKey(id));
  if (S && S.status === "sitting" && S.order.every((n) => byN[n])) {
    S.at = Date.now(); // 离开的时间不算进用时
    return sitting();
  }
  S = null;
  const last = store.get("localStorage", lastKey(id));
  if (params.get("r") === "last" && last) return results(last);
  setup();
}

function picker() {
  document.body.dataset.view = "setup";
  document.title = `选择考试 · ${siteName}`;
  topdyn.innerHTML = "";
  tools.innerHTML = "";
  app.innerHTML = `
  <div class="sheet narrow enter">
    <h1 class="h1 hei">${ui.hei.headings[8]}</h1>
    <p class="lede">没有找到这个考试代码。从下面六项里选一门。</p>
    <div class="picker">${exams.map((x) => `<a href="./exam.html?e=${x.id}"><span class="name">${esc(x.name)}<code>${esc(x.code)}</code></span><span class="num">${x.count} 题</span></a>`).join("")}</div>
  </div>`;
}

function setup() {
  stopClock();
  document.body.dataset.view = "setup";
  const last = store.get("localStorage", lastKey(id));
  const stored = store.get("sessionStorage", sessionKey(id));
  const session = stored && stored.order && stored.order.every((n) => byN[n]) ? stored : null;
  if (stored && !session) store.del("sessionStorage", sessionKey(id));
  const want = params.get("m");
  const mode = want === "practice" || want === "exam" ? want : prefs.mode || "exam";
  const pick = String(prefs.pick || "all");
  const timerOn = prefs.timer ?? exam.pace > 0;
  const limit = limitMinutes(exam, exam.count);
  document.title = `${exam.code} · ${exam.name} · ${siteName}`;
  topdyn.innerHTML = `<span class="where"><code>${esc(exam.code)}</code>${esc(exam.name)}</span>`;
  tools.innerHTML = `<a class="btn" href="./">换一门</a>`;
  const opt = (name, value, text, hint, on) => `<label><input type="radio" name="${name}" value="${value}"${on ? " checked" : ""}><i class="b"></i>${text}${hint ? `<span class="l">${hint}</span>` : ""}</label>`;
  app.innerHTML = `
  <div class="sheet narrow setup enter">
    ${session ? banner(session) : ""}
    <div class="fields"><span><b>科目</b>${esc(exam.code)}</span><span><b>模拟题</b>${exam.count} 道</span><span><b>及格线</b>720 / 1000</span></div>
    <h1 class="h1 hei">${esc(exam.name)}</h1>
    <p class="lede">${esc(exam.who)} 正式名称 ${esc(exam.en)}。</p>
    <dl class="facts">
      <div><dt>模拟题</dt><dd>${exam.count} 道</dd></div>
      <div><dt>参考限时</dt><dd>${limit ? `${limit} 分钟` : "不限时"}</dd></div>
      <div><dt>考试费</dt><dd>${exam.fee}</dd></div>
      <div><dt>正式题量</dt><dd>${exam.items} 题</dd></div>
      <div><dt>正式时长</dt><dd>${exam.minutes ? `${exam.minutes} 分钟` : "无倒计时"}</dd></div>
      <div><dt>正式题型</dt><dd>${exam.multi ? "含多选" : "单选"}</dd></div>
    </dl>
    <section class="how">
    <h2 class="h2 hei">${ui.hei.headings[0]}</h2>
    <div class="set"><p class="lab" id="l-mode">模式</p><div class="seg" role="radiogroup" aria-labelledby="l-mode">
      ${opt("mode", "exam", "考试", "计时，交卷后统一批改", mode === "exam")}
      ${opt("mode", "practice", "练习", "不计时，每题选完立刻批改", mode === "practice")}
    </div></div>
    <div class="set" id="set-timer"><p class="lab" id="l-timer">计时</p><div class="seg" role="radiogroup" aria-labelledby="l-timer">
      ${opt("timer", "1", "开", limit ? `参考限时 ${limit} 分钟` : "这门评估不计时", timerOn)}
      ${opt("timer", "0", "关", "只记录用时", !timerOn)}
    </div></div>
    <div class="set"><p class="lab" id="l-pick">题量</p><div class="seg" role="radiogroup" aria-labelledby="l-pick">
      ${picks(exam).map(([v, t]) => opt("pick", v, t, "", pick === String(v))).join("")}
    </div></div>
    <div class="actions"><button type="button" class="btn pri wide" id="start">${ui.hei.start}</button></div>
    ${last ? `<p class="note">上次成绩 <span class="pen pen-note">${correctOf(last)}/${last.order.length}</span>，估算 ${scaled(correctOf(last), last.order.length)} 分（${scaled(correctOf(last), last.order.length) >= PASS ? "通过" : "未通过"}）${day(last.endedAt)}。<button type="button" class="btn ghost sm" id="reopen">看上次成绩单</button></p>` : ""}
    </section>
    <section class="after">
    <h2 class="h2 hei">${ui.hei.headings[2]}</h2>
    <div class="notice"><ol>
      <li>这里的 <b>${exam.count} 道题是原创模拟题，不是真题</b>，按公开的考试大纲编写。</li>
      <li>量表分 = 100 + 900 × 正确率，是<b>估算</b>。官方只公布了 720 的及格线。</li>
      <li>键盘：数字 1–4 选答案，回车或 → 下一题，← 上一题，F 标记本题。</li>
      <li>正式考试只有 <b>Claude Partner Network 成员组织</b>的员工能报名。</li>
    </ol></div>
    <details><summary>${ui.hei.headings[1]}</summary>${exam.domains.length ? domainTable() : "<p class='note'>这项评估按课程划分，官方没有公布领域权重。</p>"}</details>
    <p class="note">报名前提：${esc(exam.prereq)}</p>
    <p class="note">题目原文、评分规则和本站源码都在 <a href="${repo}" target="_blank" rel="noopener">GitHub 仓库</a>，发现错误欢迎提 Issue。</p>
    </section>
  </div>`;
  syncTimerSet(mode);
  app.focus({ preventScroll: true });
  window.scrollTo(0, 0);
}

// 练习模式和不开计时的评估里，「计时」这一组留在原位但变灰，下面的内容不会上下跳。
function syncTimerSet(mode) {
  const off = mode !== "exam" || exam.pace === 0;
  $("#set-timer").classList.toggle("off", off);
  for (const input of app.querySelectorAll("#set-timer input")) input.disabled = off;
}

const correctOf = (r) => r.order.filter((n) => r.ans[n] === (byN[n] || [])[5]).length;

function banner(s) {
  return `<div class="banner" role="status"><p>上次做到第 <b>${s.i + 1}</b> 题（共 ${s.order.length} 题），已答 ${Object.keys(s.ans).length} 题，还没交卷。</p><button type="button" class="btn pri" id="resume">${ui.hei.resume}</button><button type="button" class="btn ghost" id="drop">放弃重来</button></div>`;
}

function domainTable() {
  return `<table class="tbl dom"><thead><tr><th>领域</th><th>权重</th></tr></thead><tbody>${exam.domains.map(([name, w]) => `<tr><td>${esc(name)}</td><td class="num">${w}%</td></tr>`).join("")}</tbody></table>`;
}

function begin() {
  const v = (name) => app.querySelector(`input[name=${name}]:checked`)?.value;
  const mode = v("mode") ?? prefs.mode ?? "exam";
  const pick = v("pick") ?? String(prefs.pick ?? "all");
  const timerOn = (v("timer") ?? (prefs.timer === false ? "0" : "1")) !== "0";
  store.set("localStorage", prefsKey(id), { mode, pick, timer: timerOn });
  let order = data.map((q) => q[0]);
  if (pick !== "all") order = sample(order, +pick).sort((a, b) => a - b);
  S = { v: 1, status: "sitting", mode, timer: timerOn, limit: 0, order, ans: {}, flags: [], i: 0, elapsed: 0, at: Date.now() };
  save();
  sitting();
}

function sitting() {
  const n = S.order.length;
  document.body.dataset.view = "task";
  const limit = S.timer && S.mode === "exam" ? limitMinutes(exam, n) * 60 : 0;
  S.limit = limit;
  document.title = `答题中 · ${exam.code} · ${siteName}`;
  topdyn.innerHTML = `<span class="where"><code>${esc(exam.code)}</code>${esc(exam.name)}</span>`;
  tools.innerHTML = `
    <button type="button" class="btn ghost sm" id="rail-btn" aria-expanded="false" aria-controls="railbox">${ui.hei.headings[4]}</button>
    <span class="timer" id="timer" role="timer">${clock(limit)}</span>
    <button type="button" class="btn sm" id="submit">${ui.hei.submit}</button>`;
  app.innerHTML = `
  <div class="sheet enter">
    <div class="fields"><span><b>科目</b>${esc(exam.code)}</span><span><b>模式</b>${S.mode === "exam" ? "考试" : "练习"}</span><span><b>题量</b>${n} 道</span></div>
    <div class="exam">
      <section class="q" id="q" tabindex="-1" aria-labelledby="qno"></section>
      <aside class="railbox" id="railbox" aria-label="${ui.hei.headings[4]}">
        <h2 class="h2 hei">${ui.hei.headings[4]}</h2>
        <div class="rail" id="rail"></div>
        <p class="legend"><span><i class="c"></i>当前</span><span><i class="d"></i>已答</span><span><i class="f"></i>标记</span><span><i></i>未答</span></p>
      </aside>
    </div>
  </div>`;
  const railbox = $("#railbox");
  railbox.hidden = narrow().matches;
  drawRail();
  drawQ();
  startClock(limit);
  app.focus({ preventScroll: true });
  window.scrollTo(0, 0);
}

function drawRail() {
  $("#rail").innerHTML = S.order.map((num, i) => {
    const cls = ["cell"];
    if (i === S.i) cls.push("cur");
    if (num in S.ans) cls.push("done");
    if (S.flags.includes(num)) cls.push("flag");
    return `<button type="button" class="${cls.join(" ")}" data-i="${i}" aria-label="第 ${i + 1} 题，${num in S.ans ? "已作答" : "未作答"}"${i === S.i ? ' aria-current="step"' : ""}>${i + 1}</button>`;
  }).join("");
}

function drawQ() {
  const i = S.i;
  const num = S.order[i];
  const q = byN[num];
  const chosen = S.ans[num];
  const locked = S.mode === "practice" && chosen !== undefined;
  const flagged = S.flags.includes(num);
  const box = $("#q");
  box.innerHTML = `
    <div class="q-head"><span class="q-no" id="qno">第 ${i + 1} 题<small> / ${S.order.length}</small></span><span class="tag">${esc(q[2])}</span>
      <button type="button" class="btn ghost sm flag" id="flag" aria-pressed="${flagged}">${FLAG}${flagged ? "取消标记" : "标记本题"}</button></div>
    <p class="stem">${esc(q[3])}</p>
    <div class="opts" role="radiogroup" aria-labelledby="qno">${q[4].map((text, k) => `
      <label class="opt${chosen === k ? " on" : ""}${locked ? " locked" : ""}"><input type="radio" name="opt" value="${k}"${chosen === k ? " checked" : ""}${locked ? " disabled" : ""}><i class="b"></i><span class="l">${L[k]}</span><span class="t">${esc(text)}</span></label>`).join("")}
    </div>
    ${locked ? feedback(q, chosen) : ""}
    <div class="actions stick"><button type="button" class="btn" id="prev"${i === 0 ? " disabled" : ""}>上一题</button><span class="status" id="prog">${answered()} / ${S.order.length} 已答</span><button type="button" class="btn pri" id="next">${i === S.order.length - 1 ? ui.hei.submit : ui.hei.next}</button></div>`;
  if (!reduce) {
    box.classList.remove("enter");
    void box.offsetWidth;
    box.classList.add("enter");
  }
}

// 练习模式的即时批改：连对到里程碑用连夸，上一题错了这次对了用回勇的话，其余按题固定一句。
function feedback(q, chosen) {
  const num = q[0];
  const ok = chosen === q[5];
  let line = praiseFor(id, num);
  if (ok) {
    const streak = streakAt(num);
    const prev = S.order[S.order.indexOf(num) - 1];
    if (streakPraise[streak]) line = streakPraise[streak];
    else if (prev !== undefined && S.ans[prev] !== undefined && S.ans[prev] !== byN[prev][5]) line = comebackFor(num);
  }
  const body = ok
    ? `<p class="pen">${esc(line)}</p>`
    : `<p><b class="pen pen-word">${ui.pen.wrong}。</b>正确答案是 <b>${L[q[5]]}</b>。${esc(q[6])}</p>${copyButton(num, chosen)}`;
  return `<div class="fb" role="status">${ok ? TICK : CROSS}<div>${body}</div></div>`;
}

function streakAt(num) {
  let n = 0;
  for (let i = S.order.indexOf(num); i >= 0; i--) {
    const qn = S.order[i];
    if (S.ans[qn] === byN[qn][5]) n++;
    else break;
  }
  return n;
}

const copyButton = (num, chosen) => `<button type="button" class="btn sm" data-copy="${num}" data-chosen="${chosen}">${COPY}<span>复制给 agent 的提示词</span></button>`;

function go(i) {
  if (i < 0 || i >= S.order.length) return;
  S.i = i;
  save();
  drawRail();
  drawQ();
  $("#q").focus({ preventScroll: true });
  if (narrow().matches) setRail(false);
  if (scrollY > 40) window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
}

const narrow = () => matchMedia("(max-width: 960px)");

function setRail(open) {
  $("#railbox").hidden = !open;
  $("#rail-btn").setAttribute("aria-expanded", String(open));
}

function confirmSubmit() {
  const un = S.order.length - answered();
  $("#dlg-b").innerHTML = `<h2 class="h2 hei" id="dlg-t">${ui.hei.submit}</h2><p>已答 <b>${answered()}</b> 题，未答 <b>${un}</b> 题${S.flags.length ? `，标记 <b>${S.flags.length}</b> 题` : ""}。交卷后立刻批改，不能再改答案。</p><div class="btn-row"><button type="button" class="btn ghost" id="dlg-drop">放弃本次</button><button type="button" class="btn" id="dlg-x">继续答题</button><button type="button" class="btn pri" id="dlg-ok">${ui.hei.confirmSubmit}</button></div>`;
  dlg.showModal();
}

function finish(timedOut = false) {
  stopClock();
  const r = { v: 1, id, mode: S.mode, limit: S.limit, order: S.order, ans: S.ans, flags: S.flags, elapsed: Math.round(elapsed()), endedAt: Date.now(), timedOut };
  store.del("sessionStorage", sessionKey(id));
  S = null;
  if (dlg.open) dlg.close();
  results(r);
}

// 放弃：清掉进行中的考试，不记成绩。
function abandon() {
  stopClock();
  store.del("sessionStorage", sessionKey(id));
  S = null;
  if (dlg.open) dlg.close();
  setup();
}

function results(r) {
  const n = r.order.length;
  document.body.dataset.view = "task";
  const rows = r.order.map((num) => ({ q: byN[num], c: r.ans[num] ?? -1 }));
  const correct = rows.filter((x) => x.c === x.q[5]).length;
  const sc = scaled(correct, n);
  const pass = sc >= PASS;
  Object.assign(r, { correct, score: sc, pass }); // 首页读这三个值，把成绩批到总表上
  store.set("localStorage", lastKey(id), r);
  const unanswered = rows.filter((x) => x.c < 0).length;
  const wrong = n - correct;
  let need = 0;
  while (scaled(correct + need, n) < PASS) need++;
  const notes = ["量表分 = 100 + 900 × 正确率，是估算；官方没有公布换算公式。"];
  if (n < exam.count) notes.push(`这次只抽了 ${n} 题，样本小，误差大。`);
  if (r.mode === "practice") notes.push("练习模式边做边看答案，分数偏乐观。");
  if (r.timedOut) notes.push("时间到，已自动交卷。");
  document.title = `成绩 ${sc} 分 · ${exam.code} · ${siteName}`;
  topdyn.innerHTML = `<span class="where"><code>${esc(exam.code)}</code>${esc(exam.name)}</span>`;
  tools.innerHTML = `<button type="button" class="btn" id="again">${ui.hei.again}</button><a class="btn" href="./">换一门</a>`;
  const agg = exam.domains.map(([name, w], k) => {
    const rs = rows.filter((x) => x.q[1] === k + 1);
    return { name, w, total: rs.length, ok: rs.filter((x) => x.c === x.q[5]).length };
  });
  const weak = agg.filter((d) => d.total && d.ok < d.total).sort((a, b) => a.ok / a.total - b.ok / b.total || b.w - a.w)[0];
  app.innerHTML = `
  <div class="sheet enter">
    <div class="fields"><span><b>科目</b>${esc(exam.code)}</span><span><b>模式</b>${r.mode === "exam" ? `考试${r.limit ? `，限时 ${Math.round(r.limit / 60)} 分钟` : "，不计时"}` : "练习"}</span><span><b>批改日期</b>${day(r.endedAt)}</span><div class="stamp" aria-hidden="true">${ui.hei.stamp}</div></div>
    <h1 class="h1 hei">${ui.hei.headings[3]}</h1>
    <div class="scoreboard">
      <p class="score"><span class="pen pen-score">${sc}</span><span class="of">/ 1000</span></p>
      <div><span class="verdict"><span class="pen">${pass ? ui.pen.pass : ui.pen.fail}</span>${RING}</span>
        <div class="say"><p class="pen">${esc(verdictLine(sc, pass, n))}</p><p>答对 <b>${correct}</b> / ${n} 题，${pass ? `高出及格线 <b>${sc - PASS}</b> 分` : `离及格线还差 <b>${need}</b> 题`}。</p></div></div>
    </div>
    <dl class="stats">
      <div><dt>正确率</dt><dd>${Math.round((correct / n) * 100)}%</dd></div>
      <div><dt>用时</dt><dd>${clock(r.elapsed)}</dd></div>
      <div><dt>标记</dt><dd>${r.flags.length} 题</dd></div>
      <div><dt>未答</dt><dd>${unanswered} 题</dd></div>
    </dl>
    <p class="note">${notes.join(" ")}</p>
    <h2 class="h2 hei">${ui.hei.headings[5]}</h2>
    <div class="rail graded">${rows.map((x, i) => { const ok = x.c === x.q[5]; return `<a class="cell ${ok ? "ok" : "bad"}" href="#rev-${i}" aria-label="第 ${i + 1} 题，${ok ? "答对" : x.c < 0 ? "未作答" : "答错"}">${ok ? TICK : CROSS}</a>`; }).join("")}</div>
    <p class="sr-only">答对 ${correct} 题，答错 ${wrong - unanswered} 题，未作答 ${unanswered} 题。</p>
    ${agg.length ? `<h2 class="h2 hei">${ui.hei.headings[6]}</h2><table class="tbl dom"><thead><tr><th>领域</th><th>正确率</th><th>答对</th><th>官方权重</th></tr></thead><tbody>${agg.map((d) => `<tr${d === weak ? ' class="weak"' : ""}><td>${esc(d.name)}${d === weak ? ` <span class="pen pen-note">${ui.pen.weak}</span>` : ""}</td><td><span class="bar"><i style="--w:${d.total ? Math.round((d.ok / d.total) * 100) : 0}%"></i></span></td><td class="num">${d.ok} / ${d.total}</td><td class="num">${d.w}%</td></tr>`).join("")}</tbody></table>` : ""}
    <h2 class="h2 hei">${ui.hei.headings[7]}</h2>
    <div class="seg" role="radiogroup" aria-label="筛选题目">
      <label><input type="radio" name="filter" value="all" checked data-filter><i class="b"></i>全部<span class="l">${n}</span></label>
      <label><input type="radio" name="filter" value="bad" data-filter><i class="b"></i>只看错题<span class="l">${wrong - unanswered}</span></label>
      <label><input type="radio" name="filter" value="un" data-filter><i class="b"></i>只看未答<span class="l">${unanswered}</span></label>
    </div>
    ${wrong === 0 ? `<p class="pen pen-xl say">${ui.pen.perfect}</p>` : ""}
    <div class="review">${rows.map(revHTML).join("")}</div>
    <div class="actions"><button type="button" class="btn" id="print">打印成绩单</button><button type="button" class="btn pri" id="again">${ui.hei.again}</button></div>
  </div>`;
  const ring = $(".verdict .ring path");
  ring.style.setProperty("--len", ring.getTotalLength().toFixed(0));
  app.focus({ preventScroll: true });
  window.scrollTo(0, 0);
}

// 每题的批改：只展示相关选项（选错的和答对的），其余收在「展开全部选项」后面。
function revHTML({ q, c }, i) {
  const [num, , tag, stem, options, answer, reason] = q;
  const ok = c === answer;
  const state = ok ? "ok" : c < 0 ? "un" : "bad";
  const show = new Set([answer]);
  if (c >= 0) show.add(c);
  const opts = options.map((text, k) => `
      <div class="opt opt-static${k === answer ? " key" : ""}"${show.has(k) ? "" : " hidden"}><span class="l">${L[k]}</span><span class="t">${esc(text)}</span>
        <span class="why">${k === c ? `<span>你的选择</span>${ok ? TICK : CROSS}` : ""}${k === answer && k !== c ? `<span>正确答案</span>${TICK}` : ""}</span></div>`).join("");
  const say = ok
    ? `<p class="pen">${esc(praiseFor(id, num))}</p>`
    : `<p>${c < 0 ? `${ui.pen.skipped}。` : ""}正确答案是 <b>${L[answer]}</b>。${esc(reason)}</p>`;
  return `
    <article class="rev" id="rev-${i}" data-state="${state}" data-answered="${c >= 0 ? 1 : 0}">
      ${ok ? TICK : CROSS}
      <div>
        <div class="rev-head"><span class="q-no">第 ${i + 1} 题${num === i + 1 ? "" : `<small> 原卷第 ${num} 题</small>`}</span><span class="tag">${esc(tag)}</span><span class="pen">${ok ? ui.pen.right : c < 0 ? ui.pen.skipped : ui.pen.wrong}</span></div>
        <p class="stem">${esc(stem)}</p>
        <div class="opts">${opts}</div>
        <div class="say">${say}${ok ? "" : `<div class="tools btn-row">${copyButton(num, c)}<a class="btn ghost sm" href="${repo}/blob/main/${exam.src}" target="_blank" rel="noopener">对照原题</a></div>`}</div>
        ${show.size < options.length ? '<div class="more"><button type="button" class="btn ghost sm" data-more>展开全部选项</button></div>' : ""}
      </div>
    </article>`;
}

async function copyPrompt(num, chosen, button) {
  let ok = false;
  try { await navigator.clipboard.writeText(agentPrompt(exam, byN[num], chosen)); ok = true; } catch { /* 非安全上下文或旧浏览器，退回手工选择 */ }
  if (!ok) {
    try {
      const ta = document.createElement("textarea");
      ta.value = agentPrompt(exam, byN[num], chosen);
      ta.setAttribute("readonly", "");
      ta.style.cssText = "position:fixed;left:-9999px";
      document.body.appendChild(ta);
      ta.select();
      ok = document.execCommand("copy");
      ta.remove();
    } catch { /* 仍然失败就提示手动复制 */ }
  }
  const label = $("span", button);
  const before = label.textContent;
  label.textContent = ok ? "已复制" : "复制失败，请打开原题手抄";
  button.classList.toggle("on", ok);
  $("#live").textContent = ok ? "提示词已复制，可以贴给你的 agent。" : "复制失败。";
  setTimeout(() => { label.textContent = before; button.classList.remove("on"); }, 1800);
}

function startClock(limit) {
  stopClock();
  const el = $("#timer");
  const update = () => {
    if (!S) return;
    const used = elapsed();
    const left = limit - used;
    el.textContent = clock(limit ? Math.max(0, left) : used);
    el.classList.toggle("low", limit > 0 && left <= 300);
    if (limit && left <= 0) finish(true);
  };
  update();
  timer = setInterval(update, 1000);
}

function stopClock() {
  clearInterval(timer);
  timer = 0;
}

app.addEventListener("change", (e) => {
  const input = e.target;
  if (input.name === "opt") {
    const num = S.order[S.i];
    S.ans[num] = +input.value;
    save();
    for (const row of app.querySelectorAll(".opt")) row.classList.toggle("on", row.querySelector("input").checked);
    drawRail();
    $("#prog").textContent = `${answered()} / ${S.order.length} 已答`;
    $("#q").focus({ preventScroll: true }); // 焦点离开单选框，方向键留给翻题
    if (S.mode === "practice") {
      for (const row of app.querySelectorAll(".opt")) {
        row.classList.add("locked");
        row.querySelector("input").disabled = true;
      }
      $(".actions").insertAdjacentHTML("beforebegin", feedback(byN[num], S.ans[num]));
    }
  }
  if (input.name === "mode") syncTimerSet(input.value);
  if (input.name === "filter") {
    const f = input.value;
    for (const rev of app.querySelectorAll(".rev")) {
      rev.hidden = f === "bad" ? rev.dataset.state !== "bad" : f === "un" ? rev.dataset.state !== "un" : false;
    }
  }
});

// 顶栏上的交卷、答题卡、再考一次不在 main 里，所以监听整个文档。
document.addEventListener("click", (e) => {
  const button = e.target.closest("button, a");
  if (!button) return;
  if (button.id === "start") begin();
  if (button.id === "resume") sitting();
  if (button.id === "drop") { store.del("sessionStorage", sessionKey(id)); setup(); }
  if (button.id === "reopen") results(store.get("localStorage", lastKey(id)));
  if (button.id === "prev") go(S.i - 1);
  if (button.id === "next") S.i === S.order.length - 1 ? confirmSubmit() : go(S.i + 1);
  if (button.id === "submit") confirmSubmit();
  if (button.id === "flag") {
    const num = S.order[S.i];
    S.flags = S.flags.includes(num) ? S.flags.filter((x) => x !== num) : [...S.flags, num];
    save();
    drawRail();
    drawQ();
    $("#flag").focus({ preventScroll: true });
  }
  if (button.dataset.i !== undefined) go(+button.dataset.i);
  if (button.id === "rail-btn") setRail($("#railbox").hidden);
  if (button.id === "again") begin();
  if (button.id === "print") window.print();
  if (button.hasAttribute("data-more")) {
    for (const row of button.closest(".rev").querySelectorAll(".opt-static[hidden]")) row.hidden = false;
    button.parentElement.remove();
  }
  if (button.hasAttribute("data-copy")) copyPrompt(+button.dataset.copy, +button.dataset.chosen, button);
  if (button.matches("a.cell")) {
    const target = $(button.getAttribute("href"));
    if (target && target.hidden) app.querySelector('input[name=filter][value=all]').click();
  }
});

$("#dlg").addEventListener("click", (e) => {
  if (e.target.id === "dlg-drop") abandon();
  if (e.target.id === "dlg-ok") finish();
  if (e.target.id === "dlg-x") dlg.close();
});

document.addEventListener("keydown", (e) => {
  if (!S || dlg.open || e.metaKey || e.ctrlKey || e.altKey) return;
  const onControl = e.target instanceof Element && e.target.closest("button, a, summary");
  const onOption = e.target instanceof Element && e.target.closest(".opts");
  const k = e.key;
  const pick = "1234abcd".indexOf(k.toLowerCase());
  if (pick > -1 && !e.repeat) {
    const input = app.querySelector(`input[name=opt][value="${pick % 4}"]`);
    if (input && !input.disabled) {
      input.checked = true;
      input.dispatchEvent(new Event("change", { bubbles: true }));
      e.preventDefault();
    }
    return;
  }
  if (onControl || e.repeat) return;
  if (k === "Enter") { e.preventDefault(); S.i === S.order.length - 1 ? confirmSubmit() : go(S.i + 1); return; }
  if (onOption) return; // 焦点在选项上时，方向键保持单选框的原生行为
  if (k === "ArrowRight") { e.preventDefault(); S.i === S.order.length - 1 ? confirmSubmit() : go(S.i + 1); }
  if (k === "ArrowLeft") { e.preventDefault(); go(S.i - 1); }
  if (k.toLowerCase() === "f") { e.preventDefault(); $("#flag").click(); }
});

init();
