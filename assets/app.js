/* UNO Scoreboard — https://github.com/mucahitgurbuz/uno-puan-masasi
   Locale comes from <html lang>. Scores live in localStorage, shared across
   languages so switching language never costs a game in progress. */
(function () {
  "use strict";

  var STRINGS = {
    en: {
      player: "Player {n}", scoring: "Scoring", modeClassic: "Winner collects",
      modeEach: "Everyone counts their own", limit: "Limit", newGame: "New game",
      clearRounds: "Clear rounds?",
      ruleClassic: "The player who goes out takes the total of everyone else's remaining cards. First to <strong>{n}</strong> points wins.",
      ruleEach: "Everyone adds up the cards left in their own hand. First past <strong>{n}</strong> is out — the lowest score wins.",
      toGoal: "{n} to go", atGoal: "At target", toLimit: "{n} to limit", busted: "Out",
      gameOver: "Game over", wins: "{name} wins!",
      winSubClassic: "First to {n} points, in {r} rounds.",
      winSubEach: "{bust} went past {n} — {win} finished with the fewest points.",
      startNew: "Start a new game",
      roundN: "Round {n}", cardsLeft: "Cards left", pickWinner: "Pick who went out",
      takesRound: "{name} takes this round", dealtTotal: "Dealt this round",
      countCards: "Count cards", saveRound: "Save round",
      pointsAria: "Points left in {name}'s hand", nameAria: "Player {n} name",
      history: "Round history", roundsN: "{n} rounds", colRound: "Round", colTotal: "Total",
      noRounds: "No rounds yet. The first round you save shows up here.",
      delRound: "Delete round {n}",
      padTitle: "Cards left in hand", padHint: "Tap each card left in their hand",
      padAria: "Card counter", keyAction: "Skip · Reverse · +2", keyWild: "Wild · +4",
      pts20: "20 points", pts50: "50 points", removeLast: "Remove last card",
      cancel: "Cancel", writePoints: "Enter {n} points",
      cardValues: "Card values", leftInHand: "Left in hand", faceValue: "Face value",
      actionCards: "Skip, Reverse, Draw Two", wildCards: "Wild, Wild Draw Four",
      storedNote: "Scores are kept in this browser — close the tab and the game picks up where you left it.",
      showAll: "Show everyone",
      closeStage: "Close",
      settings: "Settings",
      goal: "Goal",
      undoLast: "Undo last round",
      nextPlayer: "Enter and next",
      behindLeader: "{n} behind",
      leaderNow: "Leading",
      modeClassicHint: "Whoever goes out takes everyone else's remaining cards. First to the goal wins.",
      modeEachHint: "Everyone adds up their own remaining cards. First past the limit is out; lowest wins.",
      step1: "Who went out?",
      step2: "Cards left in the other hands"
    },
    tr: {
      player: "Oyuncu {n}", scoring: "Sayım", modeClassic: "Kazanan toplar",
      modeEach: "Herkes kendi elini yazar", limit: "Sınır", newGame: "Yeni oyun",
      clearRounds: "Turları sil?",
      ruleClassic: "Turu bitiren oyuncu, diğerlerinin elinde kalan kartların toplamını alır. <strong>{n}</strong> puana ilk ulaşan kazanır.",
      ruleEach: "Herkes elinde kalan kartların puanını kendi hanesine yazar. <strong>{n}</strong> puanı ilk geçen yanar, en düşük puan kazanır.",
      toGoal: "Hedefe {n}", atGoal: "Hedefte", toLimit: "Sınıra {n}", busted: "Yandı",
      gameOver: "Oyun bitti", wins: "{name} kazandı!",
      winSubClassic: "{n} puana ilk ulaşan o oldu. {r} tur sürdü.",
      winSubEach: "{bust} {n} puanı geçti — en az puan toplayan {win} oldu.",
      startNew: "Yeni oyun başlat",
      roundN: "{n}. tur", cardsLeft: "Elde kalanlar", pickWinner: "Turu bitiren oyuncuyu seç",
      takesRound: "{name} bu turda alıyor", dealtTotal: "Bu tur dağıtılan toplam",
      countCards: "Kart say", saveRound: "Turu kaydet",
      pointsAria: "{name} elinde kalan puan", nameAria: "Oyuncu {n} adı",
      history: "Tur geçmişi", roundsN: "{n} tur", colRound: "Tur", colTotal: "Toplam",
      noRounds: "Henüz tur yok. İlk turu kaydettiğinde buraya düşecek.",
      delRound: "{n}. turu sil",
      padTitle: "Elde kalan kartlar", padHint: "Elinde kalan kartlara tek tek dokun",
      padAria: "Kart sayacı", keyAction: "Pas · Yön · +2", keyWild: "Joker · +4",
      pts20: "20 puan", pts50: "50 puan", removeLast: "Son kartı sil",
      cancel: "Vazgeç", writePoints: "{n} puanı yaz",
      cardValues: "Kart puanları", leftInHand: "Elde kalan", faceValue: "Üzerindeki sayı kadar",
      actionCards: "Pas, Yön Değiştir, +2 Çek", wildCards: "Joker, +4 Joker",
      storedNote: "Puanlar bu tarayıcıda saklanır — sekmeyi kapatsan da oyun kaldığı yerden devam eder.",
      showAll: "Herkese göster",
      closeStage: "Kapat",
      settings: "Ayarlar",
      goal: "Hedef",
      undoLast: "Son turu geri al",
      nextPlayer: "Yaz ve sonrakine geç",
      behindLeader: "{n} geride",
      leaderNow: "Önde",
      modeClassicHint: "Turu bitiren, diğerlerinin elinde kalanı alır. Hedefe ilk ulaşan kazanır.",
      modeEachHint: "Herkes kendi elinde kalanı yazar. Sınırı ilk geçen yanar, en düşük kazanır.",
      step1: "Turu kim bitirdi?",
      step2: "Diğerlerinin elinde kalanlar"
    },
    de: {
      player: "Spieler {n}", scoring: "Zählweise", modeClassic: "Gewinner sammelt",
      modeEach: "Jeder zählt sein Blatt", limit: "Limit", newGame: "Neues Spiel",
      clearRounds: "Runden löschen?",
      ruleClassic: "Wer die Runde beendet, bekommt die Summe aller Karten, die den anderen auf der Hand bleiben. Wer zuerst <strong>{n}</strong> Punkte erreicht, gewinnt.",
      ruleEach: "Jeder schreibt die Punkte seiner übrigen Karten sich selbst gut. Wer <strong>{n}</strong> zuerst überschreitet, ist raus — die niedrigste Punktzahl gewinnt.",
      toGoal: "Noch {n}", atGoal: "Am Ziel", toLimit: "Limit in {n}", busted: "Raus",
      gameOver: "Spiel vorbei", wins: "{name} gewinnt!",
      winSubClassic: "Als Erster bei {n} Punkten, nach {r} Runden.",
      winSubEach: "{bust} hat {n} überschritten — {win} hat die wenigsten Punkte.",
      startNew: "Neues Spiel starten",
      roundN: "Runde {n}", cardsLeft: "Restkarten", pickWinner: "Wer hat die Runde beendet?",
      takesRound: "{name} bekommt diese Runde", dealtTotal: "Diese Runde verteilt",
      countCards: "Karten zählen", saveRound: "Runde speichern",
      pointsAria: "Restpunkte von {name}", nameAria: "Name von Spieler {n}",
      history: "Rundenverlauf", roundsN: "{n} Runden", colRound: "Runde", colTotal: "Gesamt",
      noRounds: "Noch keine Runde. Die erste gespeicherte Runde erscheint hier.",
      delRound: "Runde {n} löschen",
      padTitle: "Karten auf der Hand", padHint: "Tippe die restlichen Karten einzeln an",
      padAria: "Kartenzähler", keyAction: "Aussetzen · Richtung · +2", keyWild: "Joker · +4",
      pts20: "20 Punkte", pts50: "50 Punkte", removeLast: "Letzte Karte entfernen",
      cancel: "Abbrechen", writePoints: "{n} Punkte eintragen",
      cardValues: "Kartenwerte", leftInHand: "Auf der Hand", faceValue: "Aufgedruckte Zahl",
      actionCards: "Aussetzen, Richtungswechsel, Zieh Zwei", wildCards: "Joker, Joker Zieh Vier",
      storedNote: "Die Punkte bleiben in diesem Browser — Tab zu, Spiel geht später weiter.",
      showAll: "Allen zeigen",
      closeStage: "Schließen",
      settings: "Einstellungen",
      goal: "Ziel",
      undoLast: "Letzte Runde zurück",
      nextPlayer: "Eintragen & weiter",
      behindLeader: "{n} zurück",
      leaderNow: "Führt",
      modeClassicHint: "Wer rauskommt, bekommt die Restkarten aller anderen. Wer das Ziel zuerst erreicht, gewinnt.",
      modeEachHint: "Jeder zählt seine eigenen Restkarten. Wer das Limit zuerst überschreitet, ist raus; die niedrigste Zahl gewinnt.",
      step1: "Wer ist rausgekommen?",
      step2: "Restkarten der anderen"
    },
    es: {
      player: "Jugador {n}", scoring: "Recuento", modeClassic: "El ganador suma",
      modeEach: "Cada uno suma su mano", limit: "Límite", newGame: "Nueva partida",
      clearRounds: "¿Borrar rondas?",
      ruleClassic: "Quien termina la ronda se lleva la suma de las cartas que les quedan a los demás. Gana quien llegue primero a <strong>{n}</strong> puntos.",
      ruleEach: "Cada jugador anota en su casilla las cartas que le quedan. El primero en pasar de <strong>{n}</strong> queda fuera — gana la puntuación más baja.",
      toGoal: "Faltan {n}", atGoal: "En el objetivo", toLimit: "Límite en {n}", busted: "Fuera",
      gameOver: "Fin de la partida", wins: "¡Gana {name}!",
      winSubClassic: "Primero en llegar a {n} puntos, en {r} rondas.",
      winSubEach: "{bust} pasó de {n} — {win} terminó con menos puntos.",
      startNew: "Empezar otra partida",
      roundN: "Ronda {n}", cardsLeft: "Cartas restantes", pickWinner: "¿Quién terminó la ronda?",
      takesRound: "{name} se lleva esta ronda", dealtTotal: "Repartido en esta ronda",
      countCards: "Contar cartas", saveRound: "Guardar ronda",
      pointsAria: "Puntos que le quedan a {name}", nameAria: "Nombre del jugador {n}",
      history: "Historial de rondas", roundsN: "{n} rondas", colRound: "Ronda", colTotal: "Total",
      noRounds: "Aún no hay rondas. La primera que guardes aparecerá aquí.",
      delRound: "Borrar la ronda {n}",
      padTitle: "Cartas en la mano", padHint: "Toca una a una las cartas que le quedan",
      padAria: "Contador de cartas", keyAction: "Salta · Cambio · +2", keyWild: "Comodín · +4",
      pts20: "20 puntos", pts50: "50 puntos", removeLast: "Quitar la última carta",
      cancel: "Cancelar", writePoints: "Anotar {n} puntos",
      cardValues: "Valor de las cartas", leftInHand: "En la mano", faceValue: "El número impreso",
      actionCards: "Salta, Cambio de sentido, Roba dos", wildCards: "Comodín, Comodín +4",
      storedNote: "Los puntos se guardan en este navegador — cierra la pestaña y la partida sigue donde la dejaste.",
      showAll: "Mostrar a todos",
      closeStage: "Cerrar",
      settings: "Ajustes",
      goal: "Objetivo",
      undoLast: "Deshacer la última ronda",
      nextPlayer: "Anotar y siguiente",
      behindLeader: "{n} detrás",
      leaderNow: "Va en cabeza",
      modeClassicHint: "Quien se queda sin cartas se lleva las que les quedan a los demás. Gana quien llegue antes al objetivo.",
      modeEachHint: "Cada uno suma las cartas que le quedan. El primero en pasar el límite queda fuera; gana la más baja.",
      step1: "¿Quién terminó la ronda?",
      step2: "Cartas que les quedan a los demás"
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

  var draft = { w: null, pts: [null, null, null, null] };
  var padFor = null, padStack = [];
  var resetArm = false, armTimer = null;

  /* ── derived ───────────────────────────────── */
  function totals() {
    var x = [0, 0, 0, 0];
    state.rounds.forEach(function (r) { for (var i = 0; i < 4; i++) x[i] += r.p[i] || 0; });
    return x;
  }
  function order() {
    var x = totals(), hi = state.mode === "classic";
    return [0, 1, 2, 3].slice().sort(function (a, b) {
      return hi ? x[b] - x[a] || a - b : x[a] - x[b] || a - b;
    });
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
  function draftSum() {
    return draft.pts.reduce(function (s, v, i) { return i === draft.w ? s : s + (v || 0); }, 0);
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
    return "--c:var(--c" + k + ");--on:var(--on" + k + ");--n:var(--n" + k + ");--i:var(--i" + k + ")";
  }
  function clean(v) {
    var n = parseInt(String(v).replace(/[^0-9]/g, ""), 10);
    return isNaN(n) ? 0 : Math.min(n, 9999);
  }
  function commit() {
    try { localStorage.setItem(LS, JSON.stringify(state)); } catch (e) {}
    render();
  }

  /* ── view state ────────────────────────────── */
  var setOpen = state.rounds.length === 0;   // settings are only interesting before round 1
  var stageOn = false;                       // full-screen "show everyone" view
  var wakeLock = null;
  // A host page with its own static article already carries the card-value table.
  var staticTitle = !!document.querySelector("h1[data-static]");

  /* ── views ─────────────────────────────────── */
  function setbar() {
    var classic = state.mode === "classic";
    var limitLabel = classic ? t("goal") : t("limit");
    var summary = (classic ? t("modeClassic") : t("modeEach")) + " · " + limitLabel + " " + state.target;
    var head = '<button class="setToggle" id="setToggle" aria-expanded="' + setOpen + '">' +
      '<span class="eyebrow">' + t("settings") + "</span><b>" + summary + "</b>" +
      '<span class="chev" aria-hidden="true">' + (setOpen ? "▴" : "▾") + "</span></button>";

    if (!setOpen) return '<div class="setbar">' + head + "</div>";

    var modes = [["classic", t("modeClassic"), t("modeClassicHint")],
                 ["each", t("modeEach"), t("modeEachHint")]].map(function (m) {
      return '<button class="modecard" data-mode="' + m[0] + '" aria-pressed="' +
        (state.mode === m[0]) + '"><b>' + m[1] + "</b><small>" + m[2] + "</small></button>";
    }).join("");

    return '<div class="setbar open">' + head +
      '<div class="setbody">' +
        '<div class="modepick">' + modes + "</div>" +
        '<div class="limitrow">' +
          '<label><span class="eyebrow">' + limitLabel + "</span>" +
            '<input class="numfield" id="target" inputmode="numeric" value="' + state.target + '"></label>' +
          '<span class="spacer"></span>' +
          '<button class="ghost" id="reset"' +
            (resetArm ? ' style="color:var(--i1);border-color:var(--i1)"' : "") + ">" +
            (resetArm ? t("clearRounds") : t("newGame")) + "</button>" +
        "</div>" +
      "</div></div>";
  }

  function board() {
    var x = totals(), ord = order(), v = verdict(), any = x[0] + x[1] + x[2] + x[3] > 0;
    var cards = [0, 1, 2, 3].map(function (i) {
      var rank = ord.indexOf(i) + 1;
      var pct = Math.max(0, Math.min(100, (x[i] / (state.target || 500)) * 100));
      var left = Math.max(0, state.target - x[i]);
      var meta = state.mode === "classic"
        ? (left ? t("toGoal", { n: left }) : t("atGoal"))
        : (left ? t("toLimit", { n: left }) : t("busted"));
      return '' +
        '<article class="pcard' + (rank === 1 && any ? " frontrunner" : "") + '" style="' + vars(i) + '">' +
          '<div class="face">' +
            '<div class="rank">' +
              (rank === 1 && any ? '<span class="crown" aria-hidden="true">★</span>' : "") + rank + ".</div>" +
            '<div class="ovalwrap"><div class="oval"><span class="tot">' + x[i] + "</span></div></div>" +
            '<input class="pname" data-p="' + i + '" value="' + esc(name(i)) +
              '" maxlength="14" aria-label="' + esc(t("nameAria", { n: i + 1 })) + '">' +
            '<div class="rail"><i style="width:' + pct.toFixed(1) + '%"></i></div>' +
            '<div class="pmeta">' + meta + "</div>" +
          "</div>" +
        "</article>";
    }).join("");
    return '<section class="board">' + cards + "</section>" +
      '<button class="showall" id="showall"><span class="ico" aria-hidden="true">⤢</span>' +
        t("showAll") + "</button>" +
      (v ? banner(v) : "");
  }

  function banner(v) {
    var sub = state.mode === "classic"
      ? t("winSubClassic", { n: state.target, r: state.rounds.length })
      : t("winSubEach", { n: state.target, bust: esc(name(v.bust)), win: esc(name(v.win)) });
    return '' +
      '<section class="banner" style="' + vars(v.win) + '">' +
        '<div class="face">' +
          '<div class="rank">' + t("gameOver") + "</div>" +
          "<h2>" + t("wins", { name: esc(name(v.win)) }) + "</h2>" +
          "<p>" + sub + "</p>" +
          '<button class="primary" id="reset2">' + t("startNew") + "</button>" +
        "</div>" +
      "</section>";
  }

  function step(no, label) {
    return '<div class="step"><span class="stepno">' + no + "</span>" + label + "</div>";
  }

  function entry() {
    var chips = [0, 1, 2, 3].map(function (i) {
      return '<button class="chip" data-win="' + i + '" aria-pressed="' + (draft.w === i) +
        '" style="' + vars(i) + '"><span class="dot"></span><span>' + esc(name(i)) + "</span></button>";
    }).join("");

    var rows = "";
    if (draft.w !== null) {
      rows = step(2, t("step2")) + '<div class="rows">' +
        [0, 1, 2, 3].filter(function (i) { return i !== draft.w; }).map(function (i) {
          return '<div class="prow" style="' + vars(i) + '">' +
            '<span class="who"><span class="dot"></span><span>' + esc(name(i)) + "</span></span>" +
            '<button class="count" data-pad="' + i + '">' + t("countCards") + "</button>" +
            '<input class="ptsfield" data-pts="' + i + '" inputmode="numeric" placeholder="0" value="' +
              (draft.pts[i] === null ? "" : draft.pts[i]) + '" aria-label="' +
              esc(t("pointsAria", { name: name(i) })) + '">' +
            "</div>";
        }).join("") + "</div>";
    }

    var line = draft.w === null ? t("step1")
      : (state.mode === "classic" ? t("takesRound", { name: esc(name(draft.w)) }) : t("dealtTotal"));

    var undo = state.rounds.length
      ? '<button class="undo" id="undo"><span aria-hidden="true">↩</span> ' + t("undoLast") + "</button>"
      : '<span class="eyebrow">' + t("cardsLeft") + "</span>";

    return '' +
      '<section class="panel">' +
        '<div class="panelhead"><h2>' + t("roundN", { n: state.rounds.length + 1 }) + "</h2>" + undo + "</div>" +
        step(1, t("step1")) +
        '<div class="chips">' + chips + "</div>" + rows +
        '<div class="tally"><span>' + line + "</span><b>" +
          (draft.w === null ? "—" : draftSum()) + "</b></div>" +
        '<button class="primary" id="save"' + (draft.w === null ? " disabled" : "") + ">" +
          t("saveRound") + "</button>" +
      "</section>";
  }

  function log() {
    if (!state.rounds.length) {
      return '<section class="panel"><h2>' + t("history") + "</h2>" +
        '<p class="empty">' + t("noRounds") + "</p></section>";
    }
    var x = totals();
    var head = "<tr><th>" + t("colRound") + "</th>" + [0, 1, 2, 3].map(function (i) {
      return '<th class="p" style="' + vars(i) + '">' + esc(name(i).slice(0, 8)) + "</th>";
    }).join("") + "<th></th></tr>";

    var body = state.rounds.map(function (r, k) {
      var cells = [0, 1, 2, 3].map(function (i) {
        var val = r.p[i] || 0;
        return '<td class="' + (val > 0 ? "hit" : "zero") + '" style="' + vars(i) + '">' +
          (val > 0 ? "+" + val : "·") + "</td>";
      }).join("");
      return "<tr><td>" + (k + 1) + "</td>" + cells +
        '<td><button class="del" data-del="' + k + '" style="' + vars(0) + '" aria-label="' +
        esc(t("delRound", { n: k + 1 })) + '">×</button></td></tr>';
    }).join("");

    var foot = "<tr><td>" + t("colTotal") + "</td>" +
      [0, 1, 2, 3].map(function (i) { return "<td>" + x[i] + "</td>"; }).join("") + "<td></td></tr>";

    return '' +
      '<section class="panel">' +
        '<div class="panelhead"><h2>' + t("history") + "</h2>" +
          '<span class="eyebrow">' + t("roundsN", { n: state.rounds.length }) + "</span></div>" +
        '<div class="scroller"><table>' +
          '<colgroup><col style="width:48px"><col><col><col><col><col style="width:30px"></colgroup>' +
          "<thead>" + head + "</thead><tbody>" + body + "</tbody><tfoot>" + foot + "</tfoot></table></div>" +
      "</section>";
  }

  function legend() {
    return '' +
      '<section class="panel legend">' +
        '<div class="panelhead"><h2>' + t("cardValues") + "</h2>" +
          '<span class="eyebrow">' + t("leftInHand") + "</span></div>" +
        "<dl><dt>0 – 9</dt><dd>" + t("faceValue") + "</dd>" +
        "<dt>20</dt><dd>" + t("actionCards") + "</dd>" +
        "<dt>50</dt><dd>" + t("wildCards") + "</dd></dl>" +
        '<p class="note">' + t("storedNote") + "</p>" +
      "</section>";
  }

  // Which of the other players still has no value typed — drives the pad's chain button.
  function nextBlank(after) {
    var others = [0, 1, 2, 3].filter(function (i) { return i !== draft.w; });
    var from = others.indexOf(after) + 1;
    for (var k = from; k < others.length; k++) if (draft.pts[others[k]] === null) return others[k];
    for (var j = 0; j < from - 1; j++) if (draft.pts[others[j]] === null) return others[j];
    return null;
  }

  function pad() {
    if (padFor === null) return '<div class="pad" id="pad" hidden></div>';
    var sum = padStack.reduce(function (a, b) { return a + b; }, 0);
    var keys = "";
    for (var d = 0; d <= 9; d++) keys += '<button class="key" data-add="' + d + '">' + d + "</button>";
    keys += '<button class="key wide" data-add="20">' + t("keyAction") + "<small>" + t("pts20") + "</small></button>";
    keys += '<button class="key wide" data-add="50">' + t("keyWild") + "<small>" + t("pts50") + "</small></button>";
    keys += '<button class="key back" data-back="1" aria-label="' + esc(t("removeLast")) + '">⌫</button>';

    var stack = padStack.length
      ? padStack.map(function (v) { return "<em>" + v + "</em>"; }).join("")
      : '<span class="ph">' + t("padHint") + "</span>";

    var chain = nextBlank(padFor);
    var okLabel = chain === null ? t("writePoints", { n: sum })
      : t("nextPlayer") + " →";

    return '' +
      '<div class="pad" id="pad">' +
        '<div class="padbox" style="' + vars(padFor) + '" role="dialog" aria-label="' + esc(t("padAria")) + '">' +
          '<div class="padhead"><div><span class="eyebrow">' + t("padTitle") + "</span><b>" +
            esc(name(padFor)) + "</b></div>" +
            '<div class="padsum">' + sum + "</div></div>" +
          '<div class="stack">' + stack + "</div>" +
          '<div class="keys">' + keys + "</div>" +
          '<div class="padfoot">' +
            '<button class="ghost" data-padcancel="1">' + t("cancel") + "</button>" +
            '<button class="primary" data-padok="1">' + okLabel + "</button>" +
          "</div>" +
        "</div>" +
      "</div>";
  }

  /* The whole point of "show everyone": scores only, big, ranked, nothing else
     on screen. Sized in vh so one row per player fills the height in portrait
     and landscape alike — hand the phone round without rotating it back. */
  function stage() {
    if (!stageOn) return '<div class="stage" id="stage" hidden></div>';
    var x = totals(), ord = order(), lead = x[ord[0]];
    var rows = ord.map(function (i, k) {
      var gap = Math.abs(x[i] - lead);
      var side = k === 0 ? '<span class="sgap lead">' + t("leaderNow") + "</span>"
        : '<span class="sgap">' + t("behindLeader", { n: gap }) + "</span>";
      return '<li style="' + vars(i) + '">' +
        '<span class="srank">' + (k + 1) + "</span>" +
        '<span class="sname">' + esc(name(i)) + "</span>" +
        side + '<span class="stot">' + x[i] + "</span></li>";
    }).join("");
    return '' +
      '<div class="stage" id="stage">' +
        '<div class="stagehead">' +
          "<span>" + t("roundN", { n: state.rounds.length + 1 }) + "</span>" +
          "<span>" + (state.mode === "classic" ? t("goal") : t("limit")) + " " + state.target + "</span>" +
          '<button class="stageclose" id="stageclose" aria-label="' + esc(t("closeStage")) + '">×</button>' +
        "</div>" +
        '<ol class="stagelist">' + rows + "</ol>" +
      "</div>";
  }

  function render() {
    document.getElementById("app").innerHTML =
      setbar() + board() + entry() + log() + (staticTitle ? "" : legend()) + pad() + stage();
    document.body.classList.toggle("noscroll", stageOn);
  }

  /* ── behaviour ─────────────────────────────── */
  function openStage() {
    stageOn = true; render();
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

  function closeStage() {
    stageOn = false; render();
    try {
      if (document.fullscreenElement && document.exitFullscreen) {
        var r = document.exitFullscreen(); if (r && r.catch) r.catch(function () {});
      }
    } catch (e) {}
    try { if (wakeLock) { wakeLock.release(); wakeLock = null; } } catch (e) {}
  }

  function saveRound() {
    if (draft.w === null) return;
    var p = [0, 0, 0, 0];
    if (state.mode === "classic") p[draft.w] = draftSum();
    else for (var i = 0; i < 4; i++) p[i] = i === draft.w ? 0 : (draft.pts[i] || 0);
    state.rounds.push({ w: draft.w, p: p });
    draft = { w: null, pts: [null, null, null, null] };
    setOpen = false;
    commit();
    // the new totals are above the form — bring them into view so the save is visible
    var b = document.querySelector(".board");
    if (b && b.scrollIntoView) {
      var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      b.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
    }
  }

  function newGame() {
    if (state.rounds.length && !resetArm) {
      resetArm = true; render();
      clearTimeout(armTimer);
      armTimer = setTimeout(function () { resetArm = false; render(); }, 4000);
      return;
    }
    resetArm = false; clearTimeout(armTimer);
    var keep = state.players.map(function (x) { return { n: x.n }; });
    var mode = state.mode, target = state.target;
    state = defaults();
    state.players = keep; state.mode = mode; state.target = target;
    draft = { w: null, pts: [null, null, null, null] };
    commit();
  }

  var app = document.getElementById("app");

  app.addEventListener("click", function (e) {
    var el = e.target.closest("[data-win],[data-pad],[data-del],[data-add],[data-back]," +
      "[data-padok],[data-padcancel],[data-mode],#save,#reset,#reset2,#undo,#setToggle,#showall,#stageclose");
    if (!el) {
      if (e.target.id === "pad") { padFor = null; render(); }
      if (e.target.id === "stage") closeStage();
      return;
    }
    if (el.id === "showall") return openStage();
    if (el.id === "stageclose") return closeStage();
    if (el.id === "setToggle") { setOpen = !setOpen; return render(); }
    if (el.id === "reset" || el.id === "reset2") return newGame();
    if (el.id === "save") return saveRound();
    if (el.id === "undo") { state.rounds.pop(); return commit(); }
    if (el.dataset.mode !== undefined) { state.mode = el.dataset.mode; return commit(); }
    if (el.dataset.win !== undefined) {
      var w = +el.dataset.win;
      draft.w = draft.w === w ? null : w;
      if (draft.w !== null) draft.pts[draft.w] = null;
      return render();
    }
    if (el.dataset.pad !== undefined) { padFor = +el.dataset.pad; padStack = []; return render(); }
    if (el.dataset.del !== undefined) { state.rounds.splice(+el.dataset.del, 1); return commit(); }
    if (el.dataset.add !== undefined) { padStack.push(+el.dataset.add); return render(); }
    if (el.dataset.back !== undefined) { padStack.pop(); return render(); }
    if (el.dataset.padcancel !== undefined) { padFor = null; return render(); }
    if (el.dataset.padok !== undefined) {
      draft.pts[padFor] = padStack.reduce(function (a, b) { return a + b; }, 0);
      var chain = nextBlank(padFor);          // keep counting without closing the sheet
      padFor = chain; padStack = [];
      return render();
    }
  });

  app.addEventListener("input", function (e) {
    var f = e.target;
    if (f.dataset.pts === undefined) return;
    var raw = f.value.replace(/[^0-9]/g, "").slice(0, 4);
    if (f.value !== raw) f.value = raw;
    draft.pts[+f.dataset.pts] = raw === "" ? null : parseInt(raw, 10);
    var b = app.querySelector(".tally b");
    if (b) b.textContent = draftSum();
  });

  app.addEventListener("change", function (e) {
    var f = e.target;
    if (f.id === "target") { var v = clean(f.value); state.target = v < 50 ? 50 : v; return commit(); }
    if (f.classList.contains("pname")) {
      var n = f.value.trim().slice(0, 14);
      // an untouched name stays empty so it follows the page's language
      state.players[+f.dataset.p].n = n === t("player", { n: +f.dataset.p + 1 }) ? "" : n;
      return commit();
    }
  });

  app.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && e.target.classList && e.target.classList.contains("pname")) e.target.blur();
    if (e.key !== "Escape") return;
    if (padFor !== null) { padFor = null; render(); }
    else if (stageOn) closeStage();
  });

  document.addEventListener("fullscreenchange", function () {
    // leaving full screen by a system gesture should close the stage too
    if (!document.fullscreenElement && stageOn) closeStage();
  });

  render();
})();
