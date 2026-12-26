/* Calculadoras de Sintaxis Capital. Escrito a mano: build.py genera los formularios,
   este archivo hace los cálculos y dibuja los gráficos. Sin dependencias. */
(function () {
  "use strict";
  var NUM = new Intl.NumberFormat("es-ES", { maximumFractionDigits: 1 });
  var COLORS = ["#7fd1ff", "#ff8fa3", "#6ff0b4", "#ffb86b"];
  function eur(x) {
    var n = Math.round(x), s = String(Math.abs(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ".");
    return (n < 0 ? "-" : "") + s + "\u00a0€";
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
    var narrow = window.innerWidth < 600;
    var W = narrow ? 380 : 720, H = narrow ? 260 : 300, L = narrow ? 62 : 70, R = 16, T = 16, B = 36;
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
      g += '<text x="' + x(i) + '" y="' + (H - 12) + '" text-anchor="' + (i && i === years ? "end" : "middle") + '">' + i + (i === years || i === 0 ? (i === 0 ? "" : " años") : "") + "</text>";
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
  // Escala del ahorro del IRPF (estatal + autonómica), ejercicio 2025. Revisar cada año.
  var AHORRO = [[6000, 0.19], [50000, 0.21], [200000, 0.23], [300000, 0.27], [Infinity, 0.30]];
  function taxSavings(gain) {
    var tax = 0, from = 0;
    AHORRO.forEach(function (t) { if (gain > from) tax += (Math.min(gain, t[0]) - from) * t[1]; from = t[0]; });
    return tax;
  }
  // gross withdrawal that leaves `net` after tax when a share of it is taxable gain
  function grossUp(net, share) {
    var lo = net, hi = net * 2;
    for (var k = 0; k < 60; k++) { var mid = (lo + hi) / 2; if (mid - taxSavings(mid * share) < net) lo = mid; else hi = mid; }
    return hi;
  }
  var MAXM = 100 * 12;
  function monthsTo(target, pat, mes, i) {
    var bal = pat, m = 0;
    while (bal < target && m < MAXM) { bal = bal * (1 + i) + mes; m++; }
    return bal >= target ? m : Infinity;
  }
  function needed(target, pat, i, n) {
    var grow = Math.pow(1 + i, n);
    return Math.max(0, Math.abs(i) < 1e-12 ? (target - pat) / n : (target - pat * grow) * i / (grow - 1));
  }
  function span(m) {
    if (m === Infinity) return "Más de 100 años";
    if (m === 0) return "Ya has llegado";
    var y = Math.floor(m / 12), mo = m % 12;
    return [y ? y + (y === 1 ? " año" : " años") : "", mo ? mo + (mo === 1 ? " mes" : " meses") : ""].filter(Boolean).join(" y ");
  }
  function table(title, headers, rows, note) {
    return '<div class="tbl open"><h3>' + title + '</h3><div class="tw"><table><thead><tr>' + headers.map(function (h) { return '<th scope="col">' + h + "</th>"; }).join("") +
      "</tr></thead><tbody>" + rows.map(function (r) {
        return "<tr" + (r.on ? ' class="on"' : "") + ">" + r.c.map(function (c, k) { return k ? "<td>" + c + "</td>" : '<th scope="row">' + c + "</th>"; }).join("") + "</tr>";
      }).join("") + "</tbody></table></div>" + (note ? "<p>" + note + "</p>" : "") + "</div>";
  }
  function fire(box) {
    var r = reader(box);
    var gasto = Math.max(0, r("gasto")), otros = Math.max(0, r("otros")), tasa = Math.min(100, Math.max(0.1, r("tasa", 4)));
    var pat = Math.max(0, r("pat")), mes = Math.max(0, r("mes")), edad = Math.max(0, Math.round(r("edad")));
    var rr = Math.max(-50, r("rr")), anos = Math.min(60, Math.max(1, Math.round(r("anos", 1)))), i = mrate(rr);
    var imp = r("imp", false), share = Math.min(100, Math.max(0, r("gan"))) / 100;
    function gross(g) { var net = Math.max(0, g - otros); return imp ? grossUp(net, share) : net; }
    var bruto = gross(gasto), target = bruto / (tasa / 100), tax = bruto - Math.max(0, gasto - otros);
    var months = monthsTo(target, pat, mes, i), need = needed(target, pat, i, anos * 12);
    function age(m) { return m === Infinity ? "–" : Math.floor(edad + m / 12) + " años"; }

    var horizon = Math.max(anos, months === Infinity ? anos : Math.min(60, Math.ceil(months / 12)));
    var a = [pat], b = [pat], x1 = pat, x2 = pat;
    for (var m = 1; m <= horizon * 12; m++) { x1 = x1 * (1 + i) + mes; x2 = x2 * (1 + i) + need; if (m % 12 === 0) { a.push(x1); b.push(x2); } }

    var pct = target > 0 ? Math.min(100, pat / target * 100) : 100;
    var coast = target / Math.pow(1 + i, anos * 12);
    var out = '<div class="res-g">' +
      '<div class="res" style="--c:#ff8fa3"><span>Tu número FIRE</span><b>' + eur(target) + "</b><small>" + NUM.format(100 / tasa) + " veces lo que retirarías al año</small></div>" +
      '<div class="res" style="--c:#7fd1ff"><span>Con ' + eur(mes) + " al mes " + (months === 0 || months === Infinity ? "" : "llegarías en") + "</span><b>" + span(months) + "</b><small>" +
      (months === Infinity ? "Prueba a aportar más o a bajar el gasto" : months === 0 ? "Tu patrimonio ya cubre el objetivo" : "Tendrías " + age(months)) + "</small></div>" +
      '<div class="res" style="--c:#6ff0b4"><span>Para llegar en ' + anos + (anos === 1 ? " año" : " años") + " (con " + (edad + anos) + ")</span><b>" + eur(need) + " / mes</b><small>" +
      (need === 0 ? "No necesitas aportar más" : need > mes ? eur(need - mes) + " más de lo que aportas" : eur(mes - need) + " menos de lo que aportas") + "</small></div></div>" +
      '<div class="prog"><p><span>Camino recorrido</span><b>' + NUM.format(pct) + ' %</b></p><div><i style="width:' + pct.toFixed(1) + '%"></i></div></div>' +
      '<p class="res-sum">Retirarías <strong>' + eur(bruto) + "</strong> al año, " + eur(bruto / 12) + " al mes en euros de hoy" +
      (imp ? ", de los que unos " + eur(tax) + " serían impuestos." : ". No incluye impuestos: marca la casilla para sumarlos.") + "</p>" +
      '<p class="res-sum"><strong>Coast FIRE:</strong> ' + (pat >= coast ? "con lo que ya tienes podrías dejar de aportar y llegar igualmente en " + anos + " años, si se cumple la rentabilidad." :
        "necesitarías tener hoy " + eur(coast) + " para poder dejar de aportar y llegar en " + anos + " años. Te faltan " + eur(coast - pat) + ".") + "</p>";

    var rates = [3, 3.5, 4]; if (rates.indexOf(tasa) < 0) rates.push(tasa); rates.sort(function (p, q) { return p - q; });
    var extra = table("Si cambias la tasa de retirada", ["Tasa", "Objetivo", "Tardarías", "Edad"], rates.map(function (t) {
      var tg = bruto / (t / 100), mm = monthsTo(tg, pat, mes, i);
      return { on: t === tasa, c: [NUM.format(t) + "\u00a0%", eur(tg), span(mm), age(mm)] };
    }));
    function lever(name, g, c, rate) {
      var mm = monthsTo(gross(g) / (tasa / 100), pat, c, mrate(rate)), d = mm - months;
      var diff = months === Infinity || mm === Infinity ? "–" : d === 0 ? "Igual" : span(Math.abs(d)) + (d < 0 ? " antes" : " después");
      return { c: [name, span(mm), diff] };
    }
    extra += table("Qué pasa si…", ["Cambio", "Tardarías", "Diferencia"], [
      lever("Aportas 100 € más al mes", gasto, mes + 100, rr),
      lever("Gastas un 10 % menos", gasto * 0.9, mes, rr),
      lever("Gastas un 10 % menos y lo inviertes", gasto * 0.9, mes + gasto * 0.1 / 12, rr),
      lever("La rentabilidad es 1 punto menor", gasto, mes, rr - 1)
    ]);
    function lasts(rate) {
      var bal = target, mi = mrate(rate), n = 0, w = bruto / 12;
      while (n < MAXM) { bal = bal * (1 + mi) - w; if (bal < -0.01) break; n++; }
      return n >= MAXM ? "Más de 100 años" : Math.floor(n / 12) + " años";
    }
    if (target > 0) extra += table("Cuánto duraría el dinero una vez retirado", ["Rentabilidad real", "Duraría"], [0, 1, 2, 3].map(function (q) {
      return { c: [q + "\u00a0% anual", lasts(q)] };
    }), "Con " + eur(target) + " y sacando " + eur(bruto) + " al año, ajustados a la inflación. En la realidad la rentabilidad varía, y una caída fuerte en los primeros años acorta estos plazos.");
    var series = [{ name: "Con tu aportación actual", data: a, color: "#7fd1ff" }];
    if (Math.abs(need - mes) > 1) series.push({ name: "Con la aportación necesaria", data: b, color: "#6ff0b4", dash: true });
    return { out: out, chart: lineChart(series, horizon, { target: target, label: "Evolución del patrimonio frente al objetivo" }), extra: extra };
  }

  // ---------- 3. fees ----------
  // La opción 0 es lo que ya se tiene: no paga compra inicial ni coste de cambio.
  function fees(box) {
    var r = reader(box);
    var ini = Math.max(0, r("ini")), mes = Math.max(0, r("mes")), anos = Math.min(60, Math.max(1, Math.round(r("anos", 1)))), rb = Math.max(-90, r("rb"));
    var real = r("real", false), inf = Math.max(-50, r("inf")), third = r("c3", false), g = mrate(rb), N = anos * 12;
    function defl(yr) { return real ? Math.pow(1 + inf / 100, yr) : 1; }
    box.querySelector('[data-p="2"]').hidden = !third;
    var base = ini, baseData = [ini];
    for (var m = 1; m <= N; m++) { base = base * (1 + g) + mes; if (m % 12 === 0) baseData.push(base / defl(m / 12)); }
    var D = defl(anos), res = [];
    base /= D;
    for (var k = 0; k < (third ? 3 : 2); k++) {
      var pct = Math.max(0, r("ter" + k)) + Math.max(0, r("pc" + k)), fx = Math.max(0, r("fx" + k)), op = Math.max(0, r("op" + k));
      var fm = 1 - Math.pow(1 - Math.min(99, pct) / 100, 1 / 12);
      var up = k ? Math.min(ini, Math.max(0, r("sw" + k)) + (ini > 0 ? op : 0)) : 0;
      var bal = ini - up, paid = up, path = [bal], data = [bal];
      for (m = 1; m <= N; m++) {
        bal *= 1 + g;
        var fee = Math.min(bal, bal * fm + fx / 12), buy = Math.min(mes, op);
        bal += mes - fee - buy; paid += fee + buy;
        path.push(bal);
        if (m % 12 === 0) data.push(bal / defl(m / 12));
      }
      res.push({ name: r("n" + k, "Opción " + (k + 1)), path: path, data: data, fin: bal / D, cost: base - bal / D, paid: paid / D, up: up });
    }
    var cur = res[0];
    res.forEach(function (x, q) {
      if (!q) return;
      x.gain = x.fin - cur.fin;
      // último mes en el que la opción sigue por detrás de la actual
      x.even = 0;
      for (var n = N; n >= 0; n--) if (x.path[n] < cur.path[n] - 0.005) { x.even = n + 1; break; }
    });
    var best = res.slice(1).reduce(function (p, x) { return x.gain > p.gain ? x : p; });
    var put = (ini + mes * N) / D, win = best.gain > 0.5;
    var out = '<div class="save' + (win ? "" : " no") + '">' + (win ?
      "<span>Ahorro estimado en " + anos + (anos === 1 ? " año" : " años") + " con «" + esc(best.name) + "»</span><b>" + eur(best.gain) + "</b><small>Es lo que tendrías de más frente a «" + esc(cur.name) + "»" + (real ? ", en euros de hoy" : "") + "." +
      (best.up > 0 ? (best.even <= 1 ? " Recuperas el coste del cambio desde el primer mes." : " Recuperas el coste del cambio en " + span(best.even) + ".") : "") + "</small>" :
      "<span>Con estos datos</span><b>Cambiar no te ahorra dinero</b><small>«" + esc(cur.name) + "» acaba con " + (best.gain < -0.5 ? eur(-best.gain) + " más que «" + esc(best.name) + "»" : "el mismo dinero que «" + esc(best.name) + "»") + " en " + anos + (anos === 1 ? " año" : " años") + ".</small>") + "</div>";
    out += '<div class="res-g">' + res.map(function (x, q) {
      var profit = base - put;
      return '<div class="res" style="--c:' + COLORS[q] + '"><span>Con «' + esc(x.name) + "» tendrías</span><b>" + eur(x.fin) + "</b><small>Las comisiones te cuestan " + eur(x.cost) +
        (profit > 0 && x.cost >= 0 ? ", el " + NUM.format(x.cost / profit * 100) + " % de lo que habrías ganado sin costes" : "") + "</small></div>";
    }).join("") + "</div>";
    out += '<p class="res-sum">Sin ningún coste tendrías <strong>' + eur(base) + "</strong> tras poner " + eur(ini + mes * N) + " de tu bolsillo" + (real ? " a lo largo de los años" : "") + ".</p>";

    var marks = []; [1, 5, 10, 15, 20, 25, 30, 40, 50, 60].forEach(function (y) { if (y < anos) marks.push(y); }); marks.push(anos);
    var extra = table("Cuánto ahorras según los años", ["Años", esc(cur.name)].concat(res.slice(1).reduce(function (h, x) { return h.concat([esc(x.name), "Diferencia"]); }, [])), marks.map(function (y) {
      return { on: y === anos, c: [y, eur(cur.data[y])].concat(res.slice(1).reduce(function (c, x) { var d = x.data[y] - cur.data[y]; return c.concat([eur(x.data[y]), (d >= 0.5 ? "+" : "") + eur(d)]); }, [])) };
    }));
    extra += table("De dónde sale el coste", ["Opción", "Comisiones pagadas", "Dejas de ganar", "Coste total"], res.map(function (x) {
      return { c: [esc(x.name), eur(x.paid), eur(x.cost - x.paid), eur(x.cost)] };
    }), "Lo que dejas de ganar es lo que habría rendido el dinero de las comisiones si hubiera seguido invertido.");
    var series = res.map(function (x, q) { return { name: x.name, data: x.data, color: COLORS[q] }; });
    series.push({ name: "Sin comisiones", data: baseData, color: "#c9bbd2", dash: true });
    return { out: out, chart: lineChart(series, anos, { label: "Evolución del capital con cada opción" }), extra: extra };
  }

  var CALCS = { "interes-compuesto": compound, "fire": fire, "comisiones": fees };
  function run(box) {
    var fn = CALCS[box.getAttribute("data-calc")];
    if (!fn) return;
    try {
      var res = fn(box);
      box.querySelector(".calc-out").innerHTML = res.out;
      box.querySelector(".calc-chart").innerHTML = res.chart;
      box.querySelector(".calc-extra").innerHTML = res.extra || "";
    } catch (e) { box.querySelector(".calc-out").textContent = "Revisa los datos introducidos."; }
  }
  Array.prototype.forEach.call(document.querySelectorAll(".calc[data-calc]"), function (box) {
    var t;
    box.addEventListener("input", function () { clearTimeout(t); t = setTimeout(function () { run(box); }, 120); });
    box.addEventListener("change", function () { run(box); });
    run(box);
  });
})();
