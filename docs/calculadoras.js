/* Calculadoras de Sintaxis Capital. Escrito a mano: build.py genera los formularios,
   este archivo hace los cálculos y dibuja los gráficos. Sin dependencias. */
(function () {
  "use strict";
  var NUM = new Intl.NumberFormat("es-ES", { maximumFractionDigits: 1 });
  var COLORS = ["#7fd1ff", "#ff8fa3", "#6ff0b4", "#ffb86b"];
  function eur(x) {
    var n = Math.round(x), s = String(Math.abs(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
    return (n < 0 ? "-" : "") + s + " €";
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function reader(box) {
    return function (k, def) {
      var el = box.querySelector('[data-k="' + k + '"]');
      if (!el) return def;
      if (el.type === "checkbox") return el.checked;
      if (el.type === "text") return el.value.trim() || def;
      var v = parseFloat(String(el.value).replace(",", "."));
      return isFinite(v) ? v : (def || 0);
    };
  }

  // monthly rate equivalent to an annual rate
  function mrate(annualPct) { return Math.pow(1 + annualPct / 100, 1 / 12) - 1; }

  // ---------- line chart ----------
  function lineChart(series, years, opts) {
    opts = opts || {};
    var W = 720, H = 300, L = 70, R = 16, T = 16, B = 36;
    var max = 0;
    series.forEach(function (s) { s.data.forEach(function (v) { if (v > max) max = v; }); });
    if (opts.target && opts.target > max) max = opts.target;
    if (max <= 0) max = 1;
    var mag = Math.pow(10, Math.floor(Math.log10(max)));
    var stepY = [1, 2, 2.5, 5, 10].map(function (m) { return m * mag; }).find(function (st) { return max / st <= 5; }) || mag * 10;
    var top = Math.ceil(max / stepY) * stepY;
    function x(i) { return L + (W - L - R) * i / Math.max(1, years); }
    function y(v) { return T + (H - T - B) * (1 - v / top); }
    var g = "";
    for (var v = 0; v <= top + 1e-9; v += stepY) {
      g += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y(v) + '" y2="' + y(v) + '" class="gl"/>' +
        '<text x="' + (L - 8) + '" y="' + (y(v) + 4) + '" text-anchor="end">' + short(v) + "</text>";
    }
    var every = years <= 10 ? 1 : years <= 30 ? 5 : 10;
    for (var i = 0; i <= years; i += every) {
      g += '<text x="' + x(i) + '" y="' + (H - 12) + '" text-anchor="middle">' + i + (i === years || i === 0 ? (i === 0 ? "" : " años") : "") + "</text>";
    }
    if (opts.target) {
      g += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + y(opts.target) + '" y2="' + y(opts.target) + '" class="tg"/>' +
        '<text x="' + (W - R) + '" y="' + (y(opts.target) - 6) + '" text-anchor="end" class="tgl">Objetivo</text>';
    }
    series.forEach(function (s) {
      var d = s.data.map(function (v, i) { return (i ? "L" : "M") + x(i).toFixed(1) + " " + y(v).toFixed(1); }).join(" ");
      g += '<path d="' + d + '" fill="none" stroke="' + s.color + '" stroke-width="' + (s.dash ? 2 : 3) + '"' +
        (s.dash ? ' stroke-dasharray="6 6"' : "") + ' stroke-linejoin="round"/>';
    });
    var legend = series.map(function (s) {
      return '<span><i style="background:' + s.color + (s.dash ? ";opacity:.6" : "") + '"></i>' + esc(s.name) + "</span>";
    }).join("");
    return '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="' + esc(opts.label || "Gráfico") + '">' + g + "</svg>" +
      '<p class="legend">' + legend + "</p>";
  }
  function short(v) {
    if (v >= 1e6) return NUM.format(v / 1e6) + " M€";
    if (v >= 1e3) return NUM.format(v / 1e3) + " mil €";
    return Math.round(v) + " €";
  }

  // ---------- 1. compound interest ----------
  function compound(box) {
    var r = reader(box);
    var ini = Math.max(0, r("ini")), mes = Math.max(0, r("mes")), anos = Math.min(60, Math.max(1, Math.round(r("anos", 1))));
    var inf = r("inf"), real = r("real", false);
    var names = ["Prudente", "Intermedio", "Optimista"];
    var rates = [r("r1"), r("r2"), r("r3")];
    var defl = function (yr) { return real ? Math.pow(1 + inf / 100, yr) : 1; };
    var aport = [], series = [];
    for (var yr = 0; yr <= anos; yr++) aport.push((ini + mes * 12 * yr) / defl(yr));
    var finals = rates.map(function (rate, k) {
      var i = mrate(rate), bal = ini, data = [ini];
      for (var m = 1; m <= anos * 12; m++) {
        bal = bal * (1 + i) + mes;
        if (m % 12 === 0) data.push(bal / defl(m / 12));
      }
      series.push({ name: names[k] + " (" + NUM.format(rate) + " %)", data: data, color: COLORS[k] });
      return data[anos];
    });
    series.push({ name: "Dinero aportado", data: aport, color: "#c9bbd2", dash: true });
    var put = ini + mes * 12 * anos;
    var cards = finals.map(function (f, k) {
      var gain = f - aport[anos];
      return '<div class="res" style="--c:' + COLORS[k] + '"><span>' + names[k] + " · " + NUM.format(rates[k]) + " %</span><b>" + eur(f) + "</b>" +
        "<small>" + (gain >= 0 ? "Rendimientos: " : "Pérdida: ") + eur(Math.abs(gain)) + "</small></div>";
    }).join("");
    var out = '<div class="res-g">' + cards + "</div>" +
      '<p class="res-sum">En ' + anos + " años aportarías <strong>" + eur(put) + "</strong> de tu bolsillo" +
      (real ? ", que equivalen a " + eur(aport[anos]) + " si las sumamos en euros de hoy. Resultados en euros de hoy, con una inflación del " + NUM.format(inf) + " % anual." :
        ". Con una inflación del " + NUM.format(inf) + " % anual, 100.000 € de dentro de " + anos + " años equivaldrían a unos " + eur(100000 / Math.pow(1 + inf / 100, anos)) + " de hoy.") + "</p>";
    var rows = "";
    var step = anos <= 10 ? 1 : 5;
    for (var y = step; y <= anos; y += step) rows += row(y);
    if (anos % step) rows += row(anos);
    function row(y) {
      return "<tr><td>" + y + "</td><td>" + eur(aport[y]) + "</td>" + series.slice(0, 3).map(function (s) { return "<td>" + eur(s.data[y]) + "</td>"; }).join("") + "</tr>";
    }
    out += '<details class="tbl"><summary>Ver la evolución año a año</summary><div class="tw"><table><thead><tr><th>Año</th><th>Aportado</th>' +
      names.map(function (n) { return "<th>" + n + "</th>"; }).join("") + "</tr></thead><tbody>" + rows + "</tbody></table></div></details>";
    return { out: out, chart: lineChart(series, anos, { label: "Evolución del capital en cada escenario" }) };
  }

  // ---------- 2. FIRE ----------
  function fire(box) {
    var r = reader(box);
    var gasto = Math.max(0, r("gasto")), tasa = Math.max(0.1, r("tasa", 4)), pat = Math.max(0, r("pat")), mes = Math.max(0, r("mes"));
    var rr = r("rr"), anos = Math.min(60, Math.max(1, Math.round(r("anos", 1))));
    var target = gasto / (tasa / 100), i = mrate(rr);
    var bal = pat, months = 0, data = [pat];
    while (bal < target && months < 100 * 12) { bal = bal * (1 + i) + mes; months++; if (months % 12 === 0 && months <= 60 * 12) data.push(bal); }
    var reached = bal >= target;
    var n = anos * 12, grow = Math.pow(1 + i, n);
    var need = Math.abs(i) < 1e-12 ? (target - pat) / n : (target - pat * grow) * i / (grow - 1);
    need = Math.max(0, need);
    // chart: own path for the chosen horizon, current contribution vs needed contribution
    var horizon = Math.max(anos, reached ? Math.min(60, Math.ceil(months / 12)) : anos);
    var a = [pat], b = [pat], x1 = pat, x2 = pat;
    for (var m = 1; m <= horizon * 12; m++) { x1 = x1 * (1 + i) + mes; x2 = x2 * (1 + i) + need; if (m % 12 === 0) { a.push(x1); b.push(x2); } }
    var yrs = Math.floor(months / 12), mo = months % 12;
    var when = target <= pat ? "Ya lo has alcanzado" : reached ? yrs + (yrs === 1 ? " año" : " años") + (mo ? " y " + mo + (mo === 1 ? " mes" : " meses") : "") : "Más de 100 años";
    var out = '<div class="res-g">' +
      '<div class="res" style="--c:#ff8fa3"><span>Tu objetivo FIRE</span><b>' + eur(target) + "</b><small>" + NUM.format(100 / tasa) + " veces tu gasto anual</small></div>" +
      '<div class="res" style="--c:#7fd1ff"><span>Con ' + eur(mes) + " al mes llegarías en</span><b>" + when + "</b><small>Rentabilidad real del " + NUM.format(rr) + " %</small></div>" +
      '<div class="res" style="--c:#6ff0b4"><span>Para llegar en ' + anos + " años necesitas aportar</span><b>" + eur(need) + " / mes</b><small>" +
      (need > mes ? eur(need - mes) + " más de lo que aportas" : need === 0 ? "Tu patrimonio actual ya basta" : "Te sobran " + eur(mes - need) + " al mes") + "</small></div></div>" +
      '<p class="res-sum">Con un patrimonio de ' + eur(target) + " y una retirada del " + NUM.format(tasa) + " % podrías sacar unos <strong>" + eur(target * tasa / 100) +
      "</strong> al año, o " + eur(target * tasa / 1200) + " al mes, en euros de hoy y antes de impuestos.</p>";
    var series = [{ name: "Con tu aportación actual", data: a, color: "#7fd1ff" }];
    if (Math.abs(need - mes) > 1) series.push({ name: "Con la aportación necesaria", data: b, color: "#6ff0b4", dash: true });
    return { out: out, chart: lineChart(series, horizon, { target: target, label: "Evolución del patrimonio frente al objetivo" }) };
  }

  // ---------- 3. fees ----------
  function fees(box) {
    var r = reader(box);
    var ini = Math.max(0, r("ini")), mes = Math.max(0, r("mes")), anos = Math.min(60, Math.max(1, Math.round(r("anos", 1)))), rb = r("rb");
    var g = mrate(rb);
    var base = ini, baseData = [ini];
    for (var m = 1; m <= anos * 12; m++) { base = base * (1 + g) + mes; if (m % 12 === 0) baseData.push(base); }
    var series = [], res = [];
    for (var k = 0; k < 3; k++) {
      var name = r("n" + k, "Producto " + (k + 1));
      var pct = Math.max(0, r("ter" + k)) + Math.max(0, r("pc" + k));
      var fx = Math.max(0, r("fx" + k)), op = Math.max(0, r("op" + k));
      var fm = 1 - Math.pow(1 - Math.min(99, pct) / 100, 1 / 12);
      var bal = Math.max(0, ini - (ini > 0 ? op : 0)), paid = ini > 0 ? op : 0, data = [bal];
      for (m = 1; m <= anos * 12; m++) {
        bal = bal * (1 + g);
        var fee = bal * fm + fx / 12;
        paid += fee; bal -= fee;
        if (mes > 0) { bal += Math.max(0, mes - op); paid += Math.min(mes, op); }
        if (bal < 0) bal = 0;
        if (m % 12 === 0) data.push(bal);
      }
      series.push({ name: name, data: data, color: COLORS[k] });
      res.push({ name: name, fin: bal, cost: base - bal, paid: paid, pct: pct });
    }
    series.push({ name: "Sin comisiones", data: baseData, color: "#c9bbd2", dash: true });
    var best = Math.max.apply(null, res.map(function (x) { return x.fin; }));
    var out = '<div class="res-g">' + res.map(function (x, k) {
      return '<div class="res" style="--c:' + COLORS[k] + '"><span>' + esc(x.name) + "</span><b>" + eur(x.fin) + "</b><small>Coste total de comisiones: " + eur(x.cost) +
        (x.fin < best - 0.5 ? "<br>" + eur(best - x.fin) + " menos que la opción más barata" : "<br>La opción más barata en este caso") + "</small></div>";
    }).join("") + "</div>";
    var maxCost = Math.max.apply(null, res.map(function (x) { return x.cost; })) || 1;
    out += '<div class="bars" aria-label="Coste total de las comisiones">' + res.map(function (x, k) {
      return '<div class="bar"><span>' + esc(x.name) + '</span><div><i style="width:' + Math.max(1, x.cost / maxCost * 100).toFixed(1) + "%;background:" + COLORS[k] + '"></i></div><b>' + eur(x.cost) + "</b></div>";
    }).join("") + "</div>";
    out += '<p class="res-sum">Sin ningún coste tendrías <strong>' + eur(base) + "</strong> tras aportar " + eur(ini + mes * 12 * anos) +
      ". El coste total incluye lo que pagas y lo que ese dinero habría rendido si se hubiera quedado invertido.</p>";
    return { out: out, chart: lineChart(series, anos, { label: "Evolución del capital con cada producto" }) };
  }

  var CALCS = { "interes-compuesto": compound, "fire": fire, "comisiones": fees };
  function run(box) {
    var fn = CALCS[box.getAttribute("data-calc")];
    if (!fn) return;
    try {
      var res = fn(box);
      box.querySelector(".calc-out").innerHTML = res.out;
      box.querySelector(".calc-chart").innerHTML = res.chart;
    } catch (e) { box.querySelector(".calc-out").textContent = "Revisa los datos introducidos."; }
  }
  Array.prototype.forEach.call(document.querySelectorAll(".calc[data-calc]"), function (box) {
    var t;
    box.addEventListener("input", function () { clearTimeout(t); t = setTimeout(function () { run(box); }, 120); });
    box.addEventListener("change", function () { run(box); });
    run(box);
  });
})();
