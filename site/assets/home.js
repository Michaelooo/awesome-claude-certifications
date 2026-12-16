// 首页：按类别筛选总表，并把这台浏览器里上一次的成绩批到对应的行上。成绩数据由答题页写入 localStorage。
(function () {
  "use strict";
  var read = function (key) {
    try { return JSON.parse(localStorage.getItem(key)); } catch (e) { return null; }
  };
  var catalog = document.getElementById("catalog");
  var total = +catalog.dataset.total;
  var names = { all: "全部六项", base: "基础级", pro: "专业级", badge: "徽章" };
  var done = 0;

  for (var i = 0; i < catalog.tBodies[0].rows.length; i++) {
    mark(catalog.tBodies[0].rows[i]);
  }

  function mark(row) {
    var last = read("sheet:last:" + row.dataset.id);
    if (!last || typeof last.correct !== "number" || typeof last.score !== "number") return;
    done++;
    var pass = last.score >= 720;
    row.classList.add("on");
    row.querySelector(".c-last").innerHTML =
      '<span class="pen pen-note">' + last.correct + "/" + last.order.length + "</span>" +
      '<span class="muted">估算 ' + last.score + "，" + (pass ? "通过" : "未通过") + "</span>";
    row.querySelector(".c-act").innerHTML =
      '<a class="btn sm pri" href="./exam.html?e=' + row.dataset.id + "&amp;m=" + (last.mode === "practice" ? "practice" : "exam") + '">再考一次</a>' +
      '<a class="btn sm" href="./exam.html?e=' + row.dataset.id + '&amp;r=last">看错题</a>';
  }

  if (done) {
    document.getElementById("sum").innerHTML = "已做过 <b>" + done + "</b> 门 · 共 <b>" + total + "</b> 题";
    var fields = document.querySelector(".fields");
    fields.querySelector(".codes").hidden = true; // 让位给印章
    fields.insertAdjacentHTML("beforeend", '<div class="stamp" aria-hidden="true">已批改</div>');
  }

  document.getElementById("filters").addEventListener("change", function (e) {
    if (e.target.name !== "f") return;
    var shown = 0;
    var questions = 0;
    for (var i = 0; i < catalog.tBodies[0].rows.length; i++) {
      var row = catalog.tBodies[0].rows[i];
      var show = e.target.value === "all" || row.dataset.cat === e.target.value;
      row.hidden = !show;
      if (show) { shown++; questions += +row.dataset.count; }
    }
    document.getElementById("subject").textContent = shown === catalog.tBodies[0].rows.length ? names.all : names[e.target.value];
    document.getElementById("sum").innerHTML = "显示 <b>" + shown + "</b> 门 · 共 <b>" + questions + "</b> 题";
  });
})();
