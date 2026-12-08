/* UNO Scoreboard — https://github.com/mucahitgurbuz/uno-puan-masasi
   Locale comes from <html lang>. Scores live in localStorage, shared across
   languages so switching language never costs a game in progress. */
(function () {
  "use strict";

  var STRINGS = {
    en: {
      player: "Player {n}", nameAria: "Player {n} name", rename: "Rename {name}", scores: "Scores",
      cardAria: "{name}: {n} points",
      modeClassic: "Winner collects", modeEach: "Everyone counts their own",
      modeClassicHint: "Whoever goes out takes the cards left in everyone else's hands. First to the goal wins.",
      modeEachHint: "Everyone adds up their own remaining cards. When someone reaches the limit, the lowest score wins.",
      tagOfficial: "Official", tagAlt: "Lowest wins",
      goal: "Goal", limit: "Limit",
      toGoal: "{n} to go", atGoal: "At the goal", toLimit: "{n} to the limit", busted: "Out",
      gameOver: "Game over", wins: "{name} wins!",
      winSubClassic: "First to {n} points, in {r} rounds.",
      winSubEach: "{bust} went past {n} — {win} finished with the fewest points.",
      startNew: "Start a new game",
      roundN: "Round {n}", scoreRound: "Score round {n}", showAll: "Show everyone", close: "Close", back: "Back",
      setup: "Players & rules", players: "Players", scoring: "Scoring", change: "Change", done: "Done",
      newGame: "New game", clearRounds: "Clear all rounds?",
      history: "Round history", roundsN: "{n} rounds", roundsOne: "1 round", colRound: "Round", colTotal: "Total",
      noRounds: "No rounds yet. When a round ends, tap <b>{cta}</b>.",
      delRound: "Delete round {n}",
      who: "Who went out?", wentOut: "{name} went out", other: "Other", whoHint: "The player who played their last card.",
      leftInHand: "Cards left in hand", padHint: "Tap each card left in the hand", typeHint: "or type the total",
      pointsAria: "Points left in {name}'s hand", removeLast: "Remove last card", removeCard: "Remove {n}",
      kSkip: "Skip", kReverse: "Reverse", kDraw2: "Draw Two", kWild: "Wild", kWild4: "Wild Draw Four", kSwap: "Swap Hands",
      pts: "{n} pts", next: "Next: {name}", saveRound: "Save round",
      savedToast: "Round {n} saved", deletedToast: "Round {n} deleted", newGameToast: "New game started", undo: "Undo",
      storedNote: "Scores are kept in this browser — close the tab and the game picks up where you left it.",
      behindLeader: "{n} behind", leaderNow: "Leading"
    },
    tr: {
      player: "Oyuncu {n}", nameAria: "Oyuncu {n} adı", rename: "{name} adını değiştir", scores: "Puanlar",
      cardAria: "{name}: {n} puan",
      modeClassic: "Kazanan toplar", modeEach: "Herkes kendi elini yazar",
      modeClassicHint: "Turu bitiren, diğerlerinin elinde kalan kartların puanını alır. Hedefe ilk ulaşan kazanır.",
      modeEachHint: "Herkes kendi elinde kalanı yazar. Biri sınıra ulaşınca en düşük puanlı oyuncu kazanır.",
      tagOfficial: "Resmî", tagAlt: "En düşük kazanır",
      goal: "Hedef", limit: "Sınır",
      toGoal: "Hedefe {n}", atGoal: "Hedefte", toLimit: "Sınıra {n}", busted: "Yandı",
      gameOver: "Oyun bitti", wins: "{name} kazandı!",
      winSubClassic: "{n} puana ilk ulaşan o oldu. {r} tur sürdü.",
      winSubEach: "{bust} {n} puanı geçti — en az puan toplayan {win} oldu.",
      startNew: "Yeni oyun başlat",
      roundN: "{n}. tur", scoreRound: "{n}. turu yaz", showAll: "Herkese göster", close: "Kapat", back: "Geri",
      setup: "Oyuncular ve kurallar", players: "Oyuncular", scoring: "Sayım", change: "Değiştir", done: "Tamam",
      newGame: "Yeni oyun", clearRounds: "Bütün turlar silinsin mi?",
      history: "Tur geçmişi", roundsN: "{n} tur", roundsOne: "1 tur", colRound: "Tur", colTotal: "Toplam",
      noRounds: "Henüz tur yok. Tur bitince <b>{cta}</b> düğmesine dokun.",
      delRound: "{n}. turu sil",
      who: "Turu kim bitirdi?", wentOut: "{name} turu bitirdi", other: "Başka", whoHint: "Elindeki son kartı atan oyuncu.",
      leftInHand: "Elde kalan kartlar", padHint: "Elde kalan kartlara tek tek dokun", typeHint: "ya da toplamı yaz",
      pointsAria: "{name} elinde kalan puan", removeLast: "Son kartı sil", removeCard: "{n} puanı çıkar",
      kSkip: "Pas", kReverse: "Yön Değiştir", kDraw2: "+2 Çek", kWild: "Joker", kWild4: "+4 Joker", kSwap: "El Değiştir",
      pts: "{n} puan", next: "Sıradaki: {name}", saveRound: "Turu kaydet",
      savedToast: "{n}. tur kaydedildi", deletedToast: "{n}. tur silindi", newGameToast: "Yeni oyun başladı", undo: "Geri al",
      storedNote: "Puanlar bu tarayıcıda saklanır — sekmeyi kapatsan da oyun kaldığı yerden devam eder.",
      behindLeader: "{n} geride", leaderNow: "Önde"
    },
    de: {
      player: "Spieler {n}", nameAria: "Name von Spieler {n}", rename: "{name} umbenennen", scores: "Punktestand",
      cardAria: "{name}: {n} Punkte",
      modeClassic: "Gewinner sammelt", modeEach: "Jeder zählt sein Blatt",
      modeClassicHint: "Wer rauskommt, bekommt die Restkarten aller anderen gutgeschrieben. Wer das Ziel zuerst erreicht, gewinnt.",
      modeEachHint: "Jeder zählt seine eigenen Restkarten. Erreicht jemand das Limit, gewinnt die niedrigste Punktzahl.",
      tagOfficial: "Offiziell", tagAlt: "Niedrigste gewinnt",
      goal: "Ziel", limit: "Limit",
      toGoal: "Noch {n}", atGoal: "Am Ziel", toLimit: "Limit in {n}", busted: "Raus",
      gameOver: "Spiel vorbei", wins: "{name} gewinnt!",
      winSubClassic: "Als Erster bei {n} Punkten, nach {r} Runden.",
      winSubEach: "{bust} hat {n} überschritten — {win} hat die wenigsten Punkte.",
      startNew: "Neues Spiel starten",
      roundN: "Runde {n}", scoreRound: "Runde {n} eintragen", showAll: "Allen zeigen", close: "Schließen", back: "Zurück",
      setup: "Spieler & Regeln", players: "Spieler", scoring: "Zählweise", change: "Ändern", done: "Fertig",
      newGame: "Neues Spiel", clearRounds: "Alle Runden löschen?",
      history: "Rundenverlauf", roundsN: "{n} Runden", roundsOne: "1 Runde", colRound: "Runde", colTotal: "Gesamt",
      noRounds: "Noch keine Runde. Tippe nach dem Rundenende auf <b>{cta}</b>.",
      delRound: "Runde {n} löschen",
      who: "Wer ist rausgekommen?", wentOut: "{name} ist rausgekommen", other: "Andere", whoHint: "Wer seine letzte Karte abgelegt hat.",
      leftInHand: "Karten auf der Hand", padHint: "Tippe die Restkarten einzeln an", typeHint: "oder Summe eintippen",
      pointsAria: "Restpunkte von {name}", removeLast: "Letzte Karte entfernen", removeCard: "{n} entfernen",
      kSkip: "Aussetzen", kReverse: "Richtungs­wechsel", kDraw2: "Zieh Zwei", kWild: "Joker", kWild4: "Joker Zieh Vier", kSwap: "Tausch-Joker",
      pts: "{n} Pkt.", next: "Weiter: {name}", saveRound: "Runde speichern",
      savedToast: "Runde {n} gespeichert", deletedToast: "Runde {n} gelöscht", newGameToast: "Neues Spiel gestartet", undo: "Rückgängig",
      storedNote: "Die Punkte bleiben in diesem Browser — Tab zu, Spiel geht später weiter.",
      behindLeader: "{n} zurück", leaderNow: "Führt"
    },
    es: {
      player: "Jugador {n}", nameAria: "Nombre del jugador {n}", rename: "Cambiar el nombre de {name}", scores: "Puntuaciones",
      cardAria: "{name}: {n} puntos",
      modeClassic: "El ganador suma", modeEach: "Cada uno suma su mano",
      modeClassicHint: "Quien se queda sin cartas se anota las que les quedan a los demás. Gana quien llegue antes al objetivo.",
      modeEachHint: "Cada uno suma las cartas que le quedan. Cuando alguien llega al límite, gana la puntuación más baja.",
      tagOfficial: "Oficial", tagAlt: "Gana la más baja",
      goal: "Objetivo", limit: "Límite",
      toGoal: "Faltan {n}", atGoal: "En el objetivo", toLimit: "Límite en {n}", busted: "Fuera",
      gameOver: "Fin de la partida", wins: "¡Gana {name}!",
      winSubClassic: "Primero en llegar a {n} puntos, en {r} rondas.",
      winSubEach: "{bust} pasó de {n} — {win} terminó con menos puntos.",
      startNew: "Empezar otra partida",
      roundN: "Ronda {n}", scoreRound: "Anotar ronda {n}", showAll: "Mostrar a todos", close: "Cerrar", back: "Atrás",
      setup: "Jugadores y reglas", players: "Jugadores", scoring: "Recuento", change: "Cambiar", done: "Listo",
      newGame: "Nueva partida", clearRounds: "¿Borrar todas las rondas?",
      history: "Historial de rondas", roundsN: "{n} rondas", roundsOne: "1 ronda", colRound: "Ronda", colTotal: "Total",
      noRounds: "Aún no hay rondas. Cuando termine una, toca <b>{cta}</b>.",
      delRound: "Borrar la ronda {n}",
      who: "¿Quién terminó la ronda?", wentOut: "{name} terminó la ronda", other: "Otro", whoHint: "Quien jugó su última carta.",
      leftInHand: "Cartas en la mano", padHint: "Toca una a una las cartas que quedan", typeHint: "o escribe el total",
      pointsAria: "Puntos que le quedan a {name}", removeLast: "Quitar la última carta", removeCard: "Quitar {n}",
      kSkip: "Salta", kReverse: "Cambio de sentido", kDraw2: "Roba dos", kWild: "Comodín", kWild4: "Comodín +4", kSwap: "Cambio de manos",
      pts: "{n} pts", next: "Siguiente: {name}", saveRound: "Guardar ronda",
      savedToast: "Ronda {n} guardada", deletedToast: "Ronda {n} borrada", newGameToast: "Nueva partida empezada", undo: "Deshacer",
      storedNote: "Los puntos se guardan en este navegador — cierra la pestaña y la partida sigue donde la dejaste.",
      behindLeader: "{n} detrás", leaderNow: "Va en cabeza"
    }
  };

  var LANG = (document.documentElement.lang || "en").slice(0, 2).toLowerCase();
  var T = STRINGS[LANG] || STRINGS.en;
  var LS = "uno-puan-masasi";

  function t(key, vars) {
    var str = T[key] != null ? T[key] : STRINGS.en[key] || key;
    if (vars) for (var k in vars) str = str.split("{" + k + "}").join(vars[k]);
    return str;
  }

  var ICONS = {
    plus: '<path d="M12 5v14M5 12h14"/>',
    expand: '<path d="M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5"/>',
    sliders: '<path d="M4 7h9M19 7h1M4 17h1M11 17h9"/><circle cx="16" cy="7" r="2.6"/><circle cx="8" cy="17" r="2.6"/>',
    x: '<path d="M6 6l12 12M18 6L6 18"/>',
    back: '<path d="M15 5l-7 7 7 7"/>',
    bksp: '<path d="M9 5h11v14H9l-6-7z"/><path d="M12.5 9.5l4.5 5M17 9.5l-4.5 5"/>',
    pencil: '<path d="M4 20l1-4.5L16 4.5l3.5 3.5L8.5 19z"/>',
    crown: '<path d="M3 8l4.6 3.8L12 5l4.4 6.8L21 8l-1.9 11H4.9z"/>',
    skip: '<circle cx="12" cy="12" r="8"/><path d="M6.5 17.5l11-11"/>',
    reverse: '<path d="M5 9h13l-3.5-3.5M19 15H6l3.5 3.5"/>',
    swap: '<path d="M7 4v15l-3.5-3.5M17 20V5l3.5 3.5"/>'
  };
  function icon(n, cls) {
    return '<svg class="icon' + (cls ? " " + cls : "") + '" viewBox="0 0 24 24" aria-hidden="true">' + ICONS[n] + "</svg>";
  }

  /* the six cards that are not worth their face value */
  var ACTS = [
    { k: "skip", v: 20, name: "kSkip", glyph: icon("skip") },
    { k: "rev", v: 20, name: "kReverse", glyph: icon("reverse") },
    { k: "d2", v: 20, name: "kDraw2", glyph: "+2" },
    { k: "wild", v: 50, name: "kWild", wild: true, glyph: "" },
    { k: "w4", v: 50, name: "kWild4", wild: true, glyph: "<span>+4</span>" },
    { k: "swap", v: 40, name: "kSwap", wild: true, glyph: icon("swap") }
  ];

  /* ── state ─────────────────────────────────── */
  function defaults() {
    return {
      v: 2, mode: "classic", target: 500,
      players: [{ n: "" }, { n: "" }, { n: "" }, { n: "" }], rounds: []
    };
  }
  var state = defaults();
  try {
    var saved = JSON.parse(localStorage.getItem(LS) || "null");
    if (saved && saved.players && saved.players.length === 4 && saved.rounds) state = saved;
  } catch (e) {}

  function freshDraft() { return { w: null, cur: null, stacks: [[], [], [], []], seen: [false, false, false, false] }; }
  var draft = freshDraft();           // survives closing the sheet, so a stray tap never loses a count
  var ui = { sheet: null, focusName: null, stage: false, toast: null, armed: false, pop: false, celebrate: false };
  var toastTimer = null, armTimer = null, wakeLock = null, pushed = false, opener = null;
  var reduceMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ── derived ───────────────────────────────── */
  function totals() {
    var x = [0, 0, 0, 0];
    state.rounds.forEach(function (r) { for (var i = 0; i < 4; i++) x[i] += r.p[i] || 0; });
    return x;
  }
  function order() {
    var x = totals(), hi = state.mode === "classic";
    return [0, 1, 2, 3].sort(function (a, b) { return hi ? x[b] - x[a] || a - b : x[a] - x[b] || a - b; });
  }
  function rankOf(x, i) {
    var hi = state.mode === "classic", r = 1;
    for (var j = 0; j < 4; j++) if (hi ? x[j] > x[i] : x[j] < x[i]) r++;
    return r;
  }
  function verdict() {
    var x = totals();
    if (!x.some(function (v) { return v >= state.target; })) return null;
    var o = order();
    if (state.mode === "classic") return { win: o[0] };
    var bust = [0, 1, 2, 3].filter(function (i) { return x[i] >= state.target; })
      .sort(function (a, b) { return x[b] - x[a]; })[0];
    return { win: o[0], bust: bust };
  }
  function handSum(i) { return draft.stacks[i].reduce(function (s, c) { return s + c.v; }, 0); }
  function others() { return [0, 1, 2, 3].filter(function (i) { return i !== draft.w; }); }
  function roundSum() { return others().reduce(function (s, i) { return s + handSum(i); }, 0); }
  function nextUnseen() {
    var o = others(), at = o.indexOf(draft.cur);
    for (var k = 1; k < o.length; k++) { var i = o[(at + k) % o.length]; if (!draft.seen[i]) return i; }
    return null;
  }

  /* ── helpers ───────────────────────────────── */
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function name(i) { return state.players[i].n || t("player", { n: i + 1 }); }
  function vars(i) {
    var k = i + 1;
    return "--c:var(--c" + k + ");--on:var(--on" + k + ");--n:var(--n" + k + ");--i:var(--i" + k + ");--d:var(--d" + k + ")";
  }
  function clean(v) {
    var n = parseInt(String(v).replace(/[^0-9]/g, ""), 10);
    return isNaN(n) ? 0 : Math.min(n, 9999);
  }
  function dclass(n) { var l = String(n).length; return l >= 4 ? " d4" : l === 3 ? " d3" : ""; }
  function persist() { try { localStorage.setItem(LS, JSON.stringify(state)); } catch (e) {} }
  function $(id) { return document.getElementById(id); }

  /* ── board ─────────────────────────────────── */
  function boardHTML() {
    var x = totals(), v = verdict(), n = state.rounds.length;
    var any = x[0] + x[1] + x[2] + x[3] > 0;
    var last = n ? state.rounds[n - 1] : null;
    var classic = state.mode === "classic";

    var cards = [0, 1, 2, 3].map(function (i) {
      var rank = rankOf(x, i), lead = any && rank === 1;
      var out = !classic && x[i] >= state.target;
      var pct = Math.max(0, Math.min(100, (x[i] / (state.target || 500)) * 100));
      var left = Math.max(0, state.target - x[i]);
      var meta = classic ? (left ? t("toGoal", { n: left }) : t("atGoal"))
        : (left ? t("toLimit", { n: left }) : t("busted"));
      var delta = last && last.p[i] > 0 ? '<span class="pc-delta">+' + last.p[i] + "</span>" : "";
      return '<article class="pc' + (lead ? " is-lead" : "") + (out ? " is-out" : "") + '" style="' + vars(i) +
        '" data-pc="' + i + '" aria-label="' + esc(t("cardAria", { name: name(i), n: x[i] })) + '">' +
        '<div class="pc-in">' +
          '<div class="pc-top">' +
            (any ? '<span class="pc-rank">' + (lead ? icon("crown", "solid") : "") + rank + "</span>" : "<span></span>") +
            delta +
          "</div>" +
          '<div class="pc-mid"><div class="pc-oval"><span class="num' + dclass(x[i]) + '" data-tot="' + i + '">' +
            x[i] + "</span></div></div>" +
          '<button class="pc-name" data-a="setup" data-p="' + i + '" data-f="nm' + i + '" aria-label="' +
            esc(t("rename", { name: name(i) })) + '"><span>' + esc(name(i)) + "</span>" + icon("pencil") + "</button>" +
          '<div class="pc-rail"><i style="width:' + pct.toFixed(1) + '%"></i></div>' +
          '<div class="pc-meta">' + meta + "</div>" +
        "</div></article>";
    }).join("");

    var rule = '<button class="rulebar" data-a="setup" data-f="rule">' + icon("sliders") +
      '<span class="rulebar-text"><b>' + (classic ? t("modeClassic") : t("modeEach")) + "</b> · " +
        (classic ? t("goal") : t("limit")) + " " + state.target + "</span>" +
      '<span class="rulebar-go">' + (n ? t("change") : t("setup")) + "</span></button>";

    var main = v
      ? '<button class="btn btn-main" data-a="again" data-f="score">' + icon("plus") + "<span>" + t("startNew") + "</span></button>"
      : '<button class="btn btn-main" data-a="score" data-f="score">' + icon("plus") + "<span>" +
          t("scoreRound", { n: n + 1 }) + "</span></button>";

    return (v ? winHTML(v) : "") +
      '<div class="cards">' + cards + "</div>" + rule +
      '<div class="dock"><button class="btn btn-quiet" data-a="stage" data-f="stage" aria-label="' + esc(t("showAll")) + '">' +
        icon("expand") + "<span>" + t("showAll") + "</span></button>" + main + "</div>";
  }

  function winHTML(v) {
    var sub = state.mode === "classic"
      ? t("winSubClassic", { n: state.target, r: state.rounds.length })
      : t("winSubEach", { n: state.target, bust: esc(name(v.bust)), win: esc(name(v.win)) });
    var bits = "";
    if (ui.celebrate && !reduceMotion) {
      var cols = ["#D8232A", "#F2B100", "#14874A", "#135FB6", "#FFFFFF"];
      for (var k = 0; k < 26; k++) {
        bits += '<i style="left:' + (2 + Math.random() * 96).toFixed(1) + "%;background:" + cols[k % 5] +
          ";animation-delay:" + (Math.random() * 0.9).toFixed(2) + 's"></i>';
      }
    }
    return '<section class="win" style="' + vars(v.win) + '"><div class="win-in">' +
      '<span class="eyebrow">' + t("gameOver") + "</span>" +
      "<h2>" + t("wins", { name: esc(name(v.win)) }) + "</h2><p>" + sub + "</p></div>" +
      (bits ? '<div class="confetti" aria-hidden="true">' + bits + "</div>" : "") + "</section>";
  }

  /* ── rounds ────────────────────────────────── */
  function roundsHTML() {
    var n = state.rounds.length;
    var head = '<div class="sec-head"><h2>' + t("history") + "</h2>" +
      (n ? '<span class="eyebrow">' + (n === 1 ? t("roundsOne") : t("roundsN", { n: n })) + "</span>" : "") + "</div>";

    if (!n) {
      var fan = [0, 1, 2, 3].map(function (i) {
        return '<i style="background:var(--c' + (i + 1) + ");transform:rotate(" + (i * 16 - 24) + 'deg)"></i>';
      }).join("");
      return head + '<div class="panel empty"><span class="fan" aria-hidden="true">' + fan + "</span><span>" +
        t("noRounds", { cta: t("scoreRound", { n: 1 }) }) + "</span></div>" +
        '<p class="note">' + t("storedNote") + "</p>";
    }

    var x = totals(), classic = state.mode === "classic";
    var th = "<tr><th scope=\"col\">" + t("colRound") + "</th>" + [0, 1, 2, 3].map(function (i) {
      return '<th scope="col" style="' + vars(i) + '">' + esc(name(i)) + "</th>";
    }).join("") + "<th></th></tr>";

    var body = state.rounds.map(function (r, k) {
      var cells = [0, 1, 2, 3].map(function (i) {
        var val = r.p[i] || 0;
        if (val > 0) return '<td style="' + vars(i) + '">+' + val + "</td>";
        if (!classic && i === r.w) return '<td style="' + vars(i) + '">0</td>';
        return '<td class="zero">·</td>';
      }).join("");
      return "<tr><td>" + (k + 1) + "</td>" + cells +
        '<td><button class="del" data-a="del" data-k="' + k + '" data-f="del' + k + '" aria-label="' +
        esc(t("delRound", { n: k + 1 })) + '">' + icon("x") + "</button></td></tr>";
    }).join("");

    var foot = "<tr><td>" + t("colTotal") + "</td>" +
      [0, 1, 2, 3].map(function (i) { return "<td>" + x[i] + "</td>"; }).join("") + "<td></td></tr>";

    return head + '<div class="panel"><div class="scroller"><table class="log">' +
      "<thead>" + th + "</thead><tbody>" + body + "</tbody><tfoot>" + foot + "</tfoot></table></div></div>" +
      '<p class="note">' + t("storedNote") + "</p>";
  }

  /* ── round sheet ───────────────────────────── */
  function roundHTML() {
    var title = t("roundN", { n: state.rounds.length + 1 });
    var closeBtn = '<button class="iconbtn" data-a="close" data-f="close" aria-label="' + esc(t("close")) + '">' + icon("x") + "</button>";

    if (draft.w === null) {
      var x = totals();
      var who = [0, 1, 2, 3].map(function (i) {
        return '<button class="whobtn" data-a="who" data-i="' + i + '" data-f="who' + i + '" style="' + vars(i) + '">' +
          "<b>" + esc(name(i)) + '</b><span class="mini" aria-hidden="true"><span class="num">' + x[i] + "</span></span></button>";
      }).join("");
      return '<div class="sh-head"><div class="sh-title"><h2 id="sh-title">' + title + "</h2></div>" + closeBtn + "</div>" +
        '<div class="sh-body"><p class="sh-q">' + t("who") + '</p><p class="sh-sub">' + t("whoHint") + "</p>" +
        '<div class="who">' + who + "</div></div>";
    }

    var cur = draft.cur, stack = draft.stacks[cur], sum = handSum(cur);
    var tabs = others().map(function (i) {
      var s = handSum(i), blank = !draft.seen[i] && !draft.stacks[i].length;
      return '<button class="tab" role="tab" aria-selected="' + (i === cur) + '" data-a="tab" data-i="' + i +
        '" data-f="tab' + i + '" style="' + vars(i) + '"><span>' + esc(name(i)) + "</span><b" +
        (blank ? ' class="blank"' : "") + ' data-tabsum="' + i + '">' + (blank ? "–" : s) + "</b></button>";
    }).join("");

    var nums = "";
    for (var d = 0; d <= 9; d++) nums += '<button class="key" data-a="key" data-v="' + d + '" data-f="k' + d + '">' + d + "</button>";
    var acts = ACTS.map(function (a) {
      return '<button class="key act" data-a="key" data-v="' + a.v + '" data-f="k' + a.k + '" aria-label="' +
        esc(t(a.name).replace("­", "") + ", " + t("pts", { n: a.v })) + '">' +
        '<span class="glyph' + (a.wild ? " wild" : "") + '">' + a.glyph + "</span>" +
        '<span class="kp">' + a.v + '</span><span class="kn">' + t(a.name) + "</span></button>";
    }).join("");

    return '<div class="sh-head has-back">' +
        '<button class="iconbtn" data-a="back" data-f="back" aria-label="' + esc(t("back")) + '">' + icon("back") + "</button>" +
        '<div class="sh-title" style="' + vars(draft.w) + '"><h2 id="sh-title">' + title + "</h2><small>" +
          t("wentOut", { name: esc(name(draft.w)) }) + "</small></div>" + closeBtn + "</div>" +
      '<div class="sh-body" style="' + vars(cur) + '">' +
        '<div class="tabs" role="tablist">' + tabs + "</div>" +
        '<div class="count-top">' +
          '<input class="count-num" id="count" data-f="count" inputmode="numeric" pattern="[0-9]*" autocomplete="off" value="' +
            sum + '" aria-label="' + esc(t("pointsAria", { name: name(cur) })) + '">' +
          '<span class="count-lab"><b>' + esc(name(cur)) + "</b><small>" + t("leftInHand") + " · " + t("typeHint") + "</small></span>" +
          '<button class="iconbtn" data-a="bksp" data-f="bksp" aria-label="' + esc(t("removeLast")) + '">' + icon("bksp") + "</button>" +
        "</div>" +
        '<div class="tape" id="tape">' + tapeHTML(stack) + "</div>" +
        '<div class="keys-num">' + nums + "</div>" +
        '<div class="keys-act">' + acts + "</div>" +
      "</div>" +
      '<div class="sh-foot"><button class="cta" data-a="next" data-f="next" id="next">' + nextLabel() + "</button></div>";
  }

  function tapeHTML(stack) {
    if (!stack.length) return '<span class="tape-hint">' + t("padHint") + "</span>";
    return stack.map(function (c, k) {
      return '<button class="chipx' + (ui.pop && k === stack.length - 1 ? " new" : "") + '" data-a="rm" data-k="' + k +
        '" data-f="rm' + k + '" aria-label="' + esc(t("removeCard", { n: c.v })) + '">' + c.v + "</button>";
    }).join("");
  }
  function nextLabel() {
    var nx = nextUnseen();
    if (nx !== null) return "<span>" + t("next", { name: esc(name(nx)) }) + "</span>";
    return "<span>" + t("saveRound") +
      (state.mode === "classic" ? " · " + esc(name(draft.w)) + " +" + roundSum() : "") + "</span>";
  }

  /* ── setup sheet ───────────────────────────── */
  function setupHTML() {
    var classic = state.mode === "classic";
    var names = [0, 1, 2, 3].map(function (i) {
      return '<label class="namefield" style="' + vars(i) + '"><i aria-hidden="true"></i>' +
        '<input data-nm="' + i + '" data-f="in' + i + '" value="' + esc(state.players[i].n) + '" placeholder="' +
        esc(t("player", { n: i + 1 })) + '" maxlength="14" autocomplete="off" autocapitalize="words" enterkeyhint="done" aria-label="' +
        esc(t("nameAria", { n: i + 1 })) + '"></label>';
    }).join("");
    var modes = [["classic", t("modeClassic"), t("tagOfficial"), t("modeClassicHint")],
                 ["each", t("modeEach"), t("tagAlt"), t("modeEachHint")]].map(function (m) {
      return '<button class="mode" role="radio" aria-checked="' + (state.mode === m[0]) + '" data-a="mode" data-m="' + m[0] +
        '" data-f="m' + m[0] + '"><span class="radio"></span><b><em>' + m[2] + "</em>" + m[1] + "</b><small>" + m[3] + "</small></button>";
    }).join("");
    var presets = [200, 300, 500].map(function (p) {
      return '<button class="preset" data-a="preset" data-n="' + p + '" data-f="p' + p + '" aria-pressed="' +
        (state.target === p) + '">' + p + "</button>";
    }).join("");
    var label = classic ? t("goal") : t("limit");
    var custom = [200, 300, 500].indexOf(state.target) < 0;

    return '<div class="sh-head"><div class="sh-title"><h2 id="sh-title">' + t("setup") + "</h2></div>" +
        '<button class="iconbtn" data-a="close" data-f="close" aria-label="' + esc(t("close")) + '">' + icon("x") + "</button></div>" +
      '<div class="sh-body">' +
        '<div><span class="eyebrow field-label">' + t("players") + '</span><div class="names">' + names + "</div></div>" +
        '<div><span class="eyebrow field-label" id="lab-mode">' + t("scoring") + "</span>" +
          '<div class="modes" role="radiogroup" aria-labelledby="lab-mode">' + modes + "</div></div>" +
        '<div><label class="eyebrow field-label" for="target">' + label + "</label>" +
          '<div class="goal">' + presets + '<input id="target" data-f="target" inputmode="numeric" pattern="[0-9]*"' +
          (custom ? ' class="on" value="' + state.target + '"' : "") + ' placeholder="' + esc(t("other")) + '"></div></div>' +
        (state.rounds.length
          ? '<button class="danger' + (ui.armed ? " armed" : "") + '" data-a="newgame" data-f="newgame">' +
              (ui.armed ? t("clearRounds") : t("newGame")) + "</button>"
          : "") +
      "</div>" +
      '<div class="sh-foot"><button class="cta" data-a="close" data-f="done">' + t("done") + "</button></div>";
  }

  /* ── full-screen board: scores only, big, ranked ── */
  function stageHTML() {
    var x = totals(), ord = order(), lead = x[ord[0]];
    var rows = ord.map(function (i, k) {
      var gap = Math.abs(x[i] - lead);
      var side = gap === 0 ? '<span class="sgap">' + t("leaderNow") + "</span>"
        : '<span class="sgap">' + t("behindLeader", { n: gap }) + "</span>";
      return '<li style="' + vars(i) + '"><span class="srank">' + (k + 1) + '</span><span class="swho"><span class="sname">' +
        esc(name(i)) + "</span>" + side + '</span><span class="stot">' + x[i] + "</span></li>";
    }).join("");
    return '<div class="stage" role="dialog" aria-modal="true" aria-label="' + esc(t("scores")) + '">' +
      '<div class="stagehead"><span>' + t("roundN", { n: state.rounds.length + 1 }) + "</span><span>" +
        (state.mode === "classic" ? t("goal") : t("limit")) + " " + state.target + "</span>" +
        '<button class="stageclose" data-a="stage-close" data-f="stageclose" aria-label="' + esc(t("close")) + '">' +
        icon("x") + "</button></div>" +
      '<ol class="stagelist">' + rows + "</ol></div>";
  }

  /* ── rendering ─────────────────────────────── */
  var boardEl = $("board"), roundsEl = $("rounds");
  var host = {};
  ["sheet", "stage", "toast"].forEach(function (k) {
    host[k] = document.createElement("div");
    document.body.appendChild(host[k]);
  });
  host.toast.setAttribute("role", "status");
  host.toast.setAttribute("aria-live", "polite");

  function focusKey() {
    var a = document.activeElement;
    return a && a.getAttribute ? a.getAttribute("data-f") : null;
  }
  function refocus(root, key) {
    var el = key ? root.querySelector('[data-f="' + key + '"]') : null;
    if (el) { try { el.focus({ preventScroll: true }); } catch (e) { el.focus(); } }
    return !!el;
  }
  function renderBoard() {
    var k = boardEl.contains(document.activeElement) ? focusKey() : null;
    boardEl.innerHTML = boardHTML();
    refocus(boardEl, k);
    ui.celebrate = false;
  }
  function renderRounds() {
    var k = roundsEl.contains(document.activeElement) ? focusKey() : null;
    roundsEl.innerHTML = roundsHTML();
    refocus(roundsEl, k);
  }
  function renderSheet() {
    if (!ui.sheet) { host.sheet.innerHTML = ""; return; }
    var el = host.sheet.querySelector(".sheet"), inside = el && el.contains(document.activeElement), k = inside ? focusKey() : null;
    if (!el) {
      host.sheet.innerHTML = '<div class="scrim" data-scrim="1"><div class="sheet" role="dialog" aria-modal="true" ' +
        'aria-labelledby="sh-title" tabindex="-1"></div></div>';
      el = host.sheet.querySelector(".sheet");
    }
    el.innerHTML = ui.sheet === "round" ? roundHTML() : setupHTML();
    ui.pop = false;
    if (ui.focusName !== null) {
      var f = el.querySelector('[data-nm="' + ui.focusName + '"]');
      ui.focusName = null;
      if (f) { f.focus(); f.select(); return; }
    }
    if (!refocus(el, k)) { try { el.focus({ preventScroll: true }); } catch (e) { el.focus(); } }
  }
  function renderStage() { host.stage.innerHTML = ui.stage ? stageHTML() : ""; if (ui.stage) refocus(host.stage, "stageclose"); }
  function renderToast() {
    host.toast.innerHTML = ui.toast
      ? '<div class="toast"><span>' + esc(ui.toast.msg) + "</span>" +
          (ui.toast.undo ? '<button data-a="undo">' + t("undo") + "</button>" : "") + "</div>"
      : "";
  }
  function lock() { document.body.classList.toggle("locked", !!ui.sheet || ui.stage); }
  function renderPage() { renderBoard(); renderRounds(); }
  function commit() { persist(); renderPage(); }

  function toast(msg, undo) {
    ui.toast = { msg: msg, undo: undo || null };
    renderToast();
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { ui.toast = null; renderToast(); }, 7000);
  }

  function countUp(el, from, to) {
    if (!el || reduceMotion || from === to) return;
    var t0 = null;
    function step(ts) {
      if (t0 === null) t0 = ts;
      var k = Math.min(1, (ts - t0) / 650), e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(from + (to - from) * e);
      if (k < 1) requestAnimationFrame(step);
    }
    el.textContent = from;
    requestAnimationFrame(step);
  }

  /* ── overlays: one at a time, and the back button closes them ── */
  function pushHistory() {
    if (pushed) return;
    try { history.pushState({ unoOverlay: 1 }, ""); pushed = true; } catch (e) {}
  }
  function popHistory() {
    if (!pushed) return;
    pushed = false;
    try { history.back(); } catch (e) {}
  }
  function clearToast() { ui.toast = null; clearTimeout(toastTimer); renderToast(); }
  function openSheet(kind) {
    clearToast();
    opener = focusKey();
    ui.sheet = kind; ui.armed = false;
    lock(); renderSheet(); pushHistory();
  }
  function closeSheet(fromHistory) {
    if (!ui.sheet) return;
    ui.sheet = null; ui.armed = false; clearTimeout(armTimer);
    lock(); renderSheet();
    if (!fromHistory) popHistory();
    refocus(document, opener);
  }
  function openStage() {
    clearToast();
    opener = focusKey();
    ui.stage = true; lock(); renderStage(); pushHistory();
    try {
      var el = document.documentElement;
      if (el.requestFullscreen) { var r = el.requestFullscreen(); if (r && r.catch) r.catch(function () {}); }
    } catch (e) {}
    try {
      if (navigator.wakeLock && navigator.wakeLock.request) {
        navigator.wakeLock.request("screen").then(function (l) { wakeLock = l; }, function () {});
      }
    } catch (e) {}
  }
  function closeStage(fromHistory) {
    if (!ui.stage) return;
    ui.stage = false; lock(); renderStage();
    if (!fromHistory) popHistory();
    try {
      if (document.fullscreenElement && document.exitFullscreen) {
        var r = document.exitFullscreen(); if (r && r.catch) r.catch(function () {});
      }
    } catch (e) {}
    try { if (wakeLock) { wakeLock.release(); wakeLock = null; } } catch (e) {}
    refocus(document, opener);
  }

  /* ── actions ───────────────────────────────── */
  function pickWinner(i) {
    draft.w = i; draft.stacks[i] = []; draft.seen = [false, false, false, false];
    draft.cur = others()[0]; draft.seen[draft.cur] = true;
  }
  function saveRound() {
    var before = totals(), p = [0, 0, 0, 0];
    if (state.mode === "classic") p[draft.w] = roundSum();
    else others().forEach(function (i) { p[i] = handSum(i); });
    state.rounds.push({ w: draft.w, p: p });
    draft = freshDraft();
    var n = state.rounds.length, v = verdict();
    ui.celebrate = !!v;
    closeSheet();
    commit();
    var after = totals();
    for (var i = 0; i < 4; i++) {
      if (before[i] === after[i]) continue;
      countUp(boardEl.querySelector('[data-tot="' + i + '"]'), before[i], after[i]);
      var card = boardEl.querySelector('[data-pc="' + i + '"]');
      if (card) card.classList.add("bump");
    }
    toast(t("savedToast", { n: n }), function () { state.rounds.pop(); commit(); });
    var top = v ? boardEl.querySelector(".win") : boardEl;
    if (top && top.getBoundingClientRect().top < 0 && top.scrollIntoView) {
      top.scrollIntoView({ behavior: reduceMotion ? "auto" : "smooth", block: "start" });
    }
  }
  function newGame() {
    var old = state.rounds;
    state.rounds = [];
    draft = freshDraft();
    commit();
    if (old.length) toast(t("newGameToast"), function () { state.rounds = old; commit(); });
  }

  function act(a, el) {
    var d = el.dataset;
    switch (a) {
      case "score": openSheet("round"); break;
      case "setup":
        ui.focusName = d.p !== undefined ? +d.p : null;
        openSheet("setup"); break;
      case "stage": openStage(); break;
      case "stage-close": closeStage(); break;
      case "close": closeSheet(); break;
      case "again": newGame(); break;

      case "who": pickWinner(+d.i); renderSheet(); break;
      case "back": draft.w = null; draft.cur = null; renderSheet(); break;
      case "tab": draft.cur = +d.i; draft.seen[draft.cur] = true; renderSheet(); break;
      case "key":
        draft.stacks[draft.cur].push({ v: +d.v });
        ui.pop = true; renderSheet(); break;
      case "bksp": draft.stacks[draft.cur].pop(); renderSheet(); break;
      case "rm": draft.stacks[draft.cur].splice(+d.k, 1); renderSheet(); break;
      case "next":
        var nx = nextUnseen();
        if (nx === null) return saveRound();
        draft.cur = nx; draft.seen[nx] = true; renderSheet(); break;

      case "mode": state.mode = d.m; commit(); renderSheet(); break;
      case "preset": state.target = +d.n; commit(); renderSheet(); break;
      case "newgame":
        if (!ui.armed) {
          ui.armed = true; renderSheet();
          clearTimeout(armTimer);
          armTimer = setTimeout(function () { ui.armed = false; if (ui.sheet === "setup") renderSheet(); }, 4000);
        } else { closeSheet(); newGame(); }
        break;

      case "del":
        var k = +d.k, gone = state.rounds.splice(k, 1)[0];
        commit();
        toast(t("deletedToast", { n: k + 1 }), function () { state.rounds.splice(k, 0, gone); commit(); });
        break;
      case "undo":
        var fn = ui.toast && ui.toast.undo;
        ui.toast = null; clearTimeout(toastTimer); renderToast();
        if (fn) fn();
        break;
    }
  }

  document.addEventListener("click", function (e) {
    var el = e.target.closest ? e.target.closest("[data-a]") : null;
    if (el) return act(el.getAttribute("data-a"), el);
    if (e.target.getAttribute && e.target.getAttribute("data-scrim")) closeSheet();
  });

  document.addEventListener("input", function (e) {
    var f = e.target;
    if (f.id === "count") {
      // a typed total replaces whatever was tapped; later card taps add to it
      var raw = f.value.replace(/[^0-9]/g, "").slice(0, 4);
      if (f.value !== raw) f.value = raw;
      draft.stacks[draft.cur] = raw === "" ? [] : [{ v: parseInt(raw, 10) }];
      $("tape").innerHTML = tapeHTML(draft.stacks[draft.cur]);
      var b = host.sheet.querySelector('[data-tabsum="' + draft.cur + '"]');
      if (b) { b.textContent = handSum(draft.cur); b.className = ""; }
      $("next").innerHTML = nextLabel();
    } else if (f.dataset && f.dataset.nm !== undefined) {
      var i = +f.dataset.nm, n = f.value.trim().slice(0, 14);
      // an untouched name stays empty so it follows the page's language
      state.players[i].n = n === t("player", { n: i + 1 }) ? "" : n;
      commit();
    }
  });

  document.addEventListener("change", function (e) {
    if (e.target.id !== "target" || e.target.value.trim() === "") return;
    var v = clean(e.target.value);
    state.target = v < 50 ? 50 : v;
    commit();
    if (ui.sheet === "setup") renderSheet();
  });

  document.addEventListener("focusin", function (e) {
    if (e.target.id === "count" && e.target.select) e.target.select();
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if (ui.sheet) closeSheet(); else if (ui.stage) closeStage();
      return;
    }
    if (e.key === "Enter" && e.target.dataset && e.target.dataset.nm !== undefined) {
      var nxt = host.sheet.querySelector('[data-nm="' + (+e.target.dataset.nm + 1) + '"]');
      if (nxt) { nxt.focus(); nxt.select(); } else e.target.blur();
      return;
    }
    if (e.key === "Enter" && e.target.id === "count") { e.preventDefault(); var b = $("next"); if (b) b.click(); return; }
    if (e.key !== "Tab") return;
    var box = ui.sheet ? host.sheet.querySelector(".sheet") : ui.stage ? host.stage.firstChild : null;
    if (!box) return;
    var items = box.querySelectorAll("button, input");
    if (!items.length) return;
    var first = items[0], last = items[items.length - 1], a = document.activeElement;
    if (e.shiftKey && (a === first || !box.contains(a))) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && (a === last || !box.contains(a))) { e.preventDefault(); first.focus(); }
  });

  window.addEventListener("popstate", function () {
    if (!ui.sheet && !ui.stage) return;
    pushed = false;
    if (ui.sheet) closeSheet(true);
    if (ui.stage) closeStage(true);
  });

  document.addEventListener("fullscreenchange", function () {
    // leaving full screen by a system gesture should close the stage too
    if (!document.fullscreenElement && ui.stage) closeStage();
  });

  /* on phones the action dock steps aside once the scoreboard has scrolled away */
  var zone = document.querySelector(".appzone");
  if (zone && "IntersectionObserver" in window) {
    new IntersectionObserver(function (en) {
      document.body.classList.toggle("dock-away", !en[0].isIntersecting);
    }, { rootMargin: "-40% 0px 0px 0px" }).observe(zone);
  }

  renderPage();
})();
