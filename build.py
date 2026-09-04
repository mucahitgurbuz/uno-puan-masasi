#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds one static page per language from the content below.

Adding a language: add an entry here and a matching STRINGS block in
assets/app.js, then run `python3 build.py`. Everything else — hreflang
cluster, sitemap, manifests, language switcher — follows automatically.
"""
import io, json, os

SITE = "https://mucahitgurbuz.github.io/uno-puan-masasi/"
REPO = "https://github.com/mucahitgurbuz/uno-puan-masasi"
AUTHOR, AUTHOR_URL, TWITTER = "Mücahit Gürbüz", "https://mucahitgurbuz.dev", "@Sosyal_Muhendis"
LASTMOD = "2026-09-04"

L = {}

L["en"] = dict(
  h1="UNO Scoreboard",
  dir="", label="EN", native="English", locale="en_US",
  title="UNO Scoreboard — Free Online Score Tracker & Points Calculator",
  desc="Free UNO scoreboard for 4 players. Tap the cards left in a hand and it adds the points — rounds, standings and the race to 500 on one screen. No sign-up.",
  lead="A scoreboard for four-player UNO. Tap the cards left in a hand and let it do the adding.",
  og_tagline="Tap the cards left in a hand<br>and let it do the adding.",
  noscript="The scoreboard needs JavaScript to run. You can still read the UNO scoring rules below.",
  cards_h2="UNO card values",
  cards_p1="What decides a round is the cards <strong>still in everyone's hands</strong> when it ends. The official UNO values:",
  col_card="Card", col_points="Points",
  cards_rows=[("Number cards 0 – 9","Face value"),("Skip","20"),("Reverse","20"),
              ("Draw Two","20"),("Wild","50"),("Wild Draw Four","50")],
  cards_p2="Hit <strong>“Count cards”</strong> and these values come up as a keypad: tap each card left in a hand and the total builds itself, so nobody has to add up a fistful of cards in their head.",
  rules_h2="How UNO scoring works — the two common rules",
  rules_intro="Two conventions are in circulation and both are supported. Pick yours from the <strong>“Scoring”</strong> menu at the top — the standings, the progress bar and the end-of-game screen all follow your choice.",
  rule1_h3="1. Winner collects — the official rule",
  rule1_p="The player who goes out first takes the points of every card left in the other three hands, all of it <strong>into their own column</strong>. Nobody else scores that round. First to 500 wins the game.",
  rule1_ex="<b>Example:</b> you go out. The others are holding 30 points, 25 points, and a Wild Draw Four plus a 9 (59 points). You take <b>114 points</b> for that round.",
  rule2_h3="2. Everyone counts their own — the common house rule",
  rule2_p="Here nobody scores off anyone else's cards: each player adds what is left in <strong>their own hand</strong> to their own column, and whoever went out takes zero. The first player past the limit is out, and the <strong>lowest score</strong> wins. The same number is a danger line here rather than a target, and the bar on each card fills accordingly.",
  how_h2="How to use it",
  how_intro="It replaces the paper UNO score sheet: the same columns, one per player, but the adding is done for you.",
  how_steps=["Tap the names on the cards to enter the players.",
             "Pick the scoring rule and the point limit — 500 by default.",
             "When a round ends, tap <strong>the player who went out</strong>.",
             "Type what the others are holding, or tap <strong>“Count cards”</strong> and count it out card by card.",
             "<strong>“Save round”</strong> — the points land on the cards and in the round history."],
  how_p="Got a round wrong? The <strong>×</strong> in the round history removes it and every total recalculates on the spot. When someone crosses the limit the game ends by itself and names the winner.",
  faq_h2="Frequently asked questions",
  faq=[("How do you keep score in UNO?",
        "When a round ends, every card still in a hand is worth points: 0–9 at face value, Skip, Reverse and Draw Two 20 each, Wild and Wild Draw Four 50 each. Under the official rule the player who went out collects all of it; under the common house rule everyone writes down their own. The game runs to 500 points."),
       ("How many points does a game of UNO go to?",
        "The official rule ends the game at 500. House rules of 200 or 300 are common too — put whatever number you play to in the “Limit” box and the standings and end screen follow it."),
       ("How many points is a Wild card in UNO?",
        "Wild and Wild Draw Four are both 50 points. Skip, Reverse and Draw Two are 20 each, and number cards count their face value."),
       ("Do the scores survive closing the page?",
        "Yes. Scores are kept in your browser, so closing the tab and coming back on the same device picks the game up where you left it."),
       ("Can I fix a round I entered wrong?",
        "Yes. The × button in the round history deletes that round and every total recalculates immediately. You can rename players mid-game too."),
       ("How many players does it handle?",
        "This scoreboard is built for 4 players — the table UNO is most often played at."),
       ("Is it free? Do I need an account?",
        "It is free and needs no account. Open the page and play; on a phone you can add it to your home screen and use it like an app."),
       ("Does it work on iPhone and Android?",
        "Yes. It runs in any phone browser, and from Safari or Chrome you can add it to your home screen and open it like an app. Nothing to install from a store.")],
  foot_src="Open source", foot_link="View the source on GitHub",
  trademark="UNO is a registered trademark of Mattel. This is an independent scoreboard with no affiliation to Mattel.",
)

L["tr"] = dict(
  h1="UNO Puan Masası",
  dir="tr", label="TR", native="Türkçe", locale="tr_TR",
  title="UNO Puan Tablosu — Ücretsiz Online Puan Hesaplama ve Skor Takibi",
  desc="4 kişilik UNO için ücretsiz online puan tablosu. Elde kalan kartlara dokun, puanı kendisi hesaplasın; turları ve sıralamayı tek ekranda gör. Üyelik yok.",
  lead="4 kişilik UNO için puan tablosu. Elde kalan kartlara tek tek dokun, toplamı kendisi hesaplasın.",
  og_tagline="Elde kalan kartlara dokun,<br>toplamı kendisi hesaplasın.",
  noscript="Puan tablosunun çalışması için tarayıcında JavaScript’in açık olması gerekiyor. UNO puanlama kurallarını aşağıdan yine de okuyabilirsin.",
  cards_h2="UNO kart puanları",
  cards_p1="Bir tur bittiğinde puanı belirleyen şey, oyuncuların <strong>elinde kalan kartlardır</strong>. UNO’nun resmî kart değerleri şöyle:",
  col_card="Kart", col_points="Puan",
  cards_rows=[("0 – 9 sayı kartları","Üzerindeki sayı"),("Pas · Skip","20"),
              ("Yön Değiştir · Reverse","20"),("+2 Çek · Draw Two","20"),
              ("Joker · Wild","50"),("+4 Joker · Wild Draw Four","50")],
  cards_p2="<strong>“Kart say”</strong> düğmesine bastığında bu değerler tuş takımı olarak karşına çıkar: kartlara dokundukça toplam kendiliğinden birikir, kafadan hesap yapmana gerek kalmaz.",
  rules_h2="UNO’da puan nasıl tutulur? İki yaygın kural",
  rules_intro="Masadan masaya değişen iki kural var ve ikisi de destekleniyor. Üstteki <strong>“Sayım”</strong> menüsünden hangisiyle oynadığını seçmen yeterli — sıralama, ilerleme çubuğu ve bitiş ekranı seçimine göre çalışır.",
  rule1_h3="1. Kazanan toplar — resmî UNO kuralı",
  rule1_p="Turu ilk bitiren oyuncu, diğer üç oyuncunun elinde kalan bütün kartların puanını <strong>kendi hanesine</strong> yazar. Diğerleri o turdan puan almaz. 500 puana ilk ulaşan oyunu kazanır.",
  rule1_ex="<b>Örnek:</b> Turu sen bitirdin. Diğerlerinin elinde 30 puan, 25 puan ve bir +4 Joker ile 9’luk kart (59 puan) kaldı. O turdan <b>114 puan</b> alırsın.",
  rule2_h3="2. Herkes kendi elini yazar — yaygın ev kuralı",
  rule2_p="Bu kuralda kimse başkasının kartından puan almaz: her oyuncu elinde kalanı <strong>kendi hanesine</strong> yazar, turu bitiren 0 alır. Sınırı ilk geçen oyuncu yanar ve oyunu <strong>en düşük puanlı</strong> oyuncu kazanır. Aynı sayı burada hedef değil, tehlike çizgisidir; kartlardaki çubuk da ona göre dolar.",
  how_h2="Nasıl kullanılır?",
  how_intro="Kâğıt UNO puan cetvelinin yerini tutar: yine her oyuncuya bir sütun, ama toplama işini o yapar.",
  how_steps=["Kartlardaki isimlere dokunup oyuncu adlarını yaz.",
             "Sayım kuralını ve puan sınırını seç — varsayılan 500.",
             "Tur bitince <strong>turu bitiren oyuncuya</strong> dokun.",
             "Diğerlerinin elinde kalanı ya doğrudan yaz ya da <strong>“Kart say”</strong> ile kartlara tek tek dokunarak saydır.",
             "<strong>“Turu kaydet”</strong> — puanlar kartlara ve tur geçmişine işlenir."],
  how_p="Yanlış girdiğin bir turu tur geçmişindeki <strong>×</strong> ile silebilirsin; bütün toplamlar anında yeniden hesaplanır. Biri sınırı geçtiğinde oyun kendiliğinden biter ve kazananı söyler.",
  faq_h2="Sık sorulan sorular",
  faq=[("UNO’da puan nasıl hesaplanır?",
        "Tur bittiğinde oyuncuların elinde kalan her kart puan sayılır: 0–9 kartları üzerindeki sayı kadar, Pas, Yön Değiştir ve +2 Çek 20’şer, Joker ve +4 Joker 50’şer puan. Resmî kuralda turu bitiren oyuncu bu puanların hepsini alır; yaygın ev kuralında ise herkes kendi elinde kalanı kendi hanesine yazar. Oyun 500 puana kadar sürer."),
       ("UNO kaç puana kadar oynanır?",
        "Resmî kuralda oyun 500 puanda biter. Ev kurallarında 200 veya 300 de yaygındır; tablodaki “Sınır” kutusuna istediğin sayıyı yazabilirsin, sıralama ve bitiş ekranı ona göre çalışır."),
       ("UNO’da Joker kaç puan?",
        "Joker ve +4 Joker’in ikisi de 50 puandır. Pas, Yön Değiştir ve +2 Çek kartları 20’şer puan; sayı kartları ise üzerlerindeki değer kadar sayılır."),
       ("Puanlar sayfayı kapatınca kaybolur mu?",
        "Hayır. Puanlar tarayıcının kendi hafızasında tutulur; sekmeyi kapatıp aynı cihazdan geri döndüğünde oyun kaldığı yerden devam eder."),
       ("Yanlış girdiğim turu düzeltebilir miyim?",
        "Evet. Tur geçmişindeki × düğmesi o turu siler ve bütün toplamlar anında yeniden hesaplanır. Oyuncu adlarını da oyunun ortasında değiştirebilirsin."),
       ("Kaç kişi oynayabilir?",
        "Bu tablo 4 oyuncu için tasarlandı — UNO’nun en yaygın oynandığı masa düzeni."),
       ("Ücretsiz mi, üyelik gerekiyor mu?",
        "Tamamen ücretsiz ve üyeliksiz. Sayfayı açman yeterli; telefonda ana ekrana ekleyip uygulama gibi de kullanabilirsin."),
       ("iPhone ve Android’de çalışıyor mu?",
        "Evet. Her telefon tarayıcısında çalışır; Safari ya da Chrome’dan ana ekrana ekleyip uygulama gibi açabilirsin. Mağazadan bir şey indirmen gerekmez.")],
  foot_src="Açık kaynak", foot_link="GitHub’da kaynağı gör",
  trademark="UNO, Mattel’in tescilli markasıdır. Bu araç bağımsız bir puan tablosudur; Mattel ile bir ilişkisi yoktur.",
)

L["de"] = dict(
  h1="UNO Punktezähler",
  dir="de", label="DE", native="Deutsch", locale="de_DE",
  title="UNO Punktezähler — Punktetabelle und Punkterechner, kostenlos",
  desc="Kostenlose UNO-Punktetabelle für 4 Spieler. Restkarten antippen, die Punkte zählt sie selbst — Runden, Rangliste und der Weg zu 500 auf einem Bildschirm.",
  lead="Punktetabelle für UNO zu viert. Tippe die Karten an, die auf der Hand geblieben sind — das Rechnen übernimmt sie.",
  og_tagline="Restkarten antippen,<br>gezählt wird von selbst.",
  noscript="Für die Punktetabelle muss JavaScript aktiviert sein. Die UNO-Punkteregeln kannst du trotzdem unten nachlesen.",
  cards_h2="UNO Kartenwerte",
  cards_p1="Über die Punkte einer Runde entscheiden die Karten, die den Mitspielern am Ende <strong>auf der Hand bleiben</strong>. Die offiziellen Werte:",
  col_card="Karte", col_points="Punkte",
  cards_rows=[("Zahlenkarten 0 – 9","Aufgedruckte Zahl"),("Aussetzen","20"),
              ("Richtungswechsel","20"),("Zieh Zwei","20"),
              ("Joker","50"),("Joker Zieh Vier","50")],
  cards_p2="Ein Tipp auf <strong>„Karten zählen“</strong> bringt genau diese Werte als Tastenfeld: Karte für Karte antippen, die Summe wächst von selbst — niemand muss eine Handvoll Karten im Kopf addieren.",
  rules_h2="Wie wird bei UNO gezählt? Die zwei gängigen Regeln",
  rules_intro="Es sind zwei Zählweisen im Umlauf, beide werden unterstützt. Oben im Menü <strong>„Zählweise“</strong> wählst du eure — Rangliste, Fortschrittsbalken und Endbildschirm richten sich danach.",
  rule1_h3="1. Gewinner sammelt — die offizielle Regel",
  rule1_p="Wer die Runde zuerst beendet, schreibt sich die Punkte aller Karten gut, die den anderen drei <strong>auf der Hand bleiben</strong>. Die übrigen gehen leer aus. Wer zuerst 500 Punkte erreicht, gewinnt das Spiel.",
  rule1_ex="<b>Beispiel:</b> Du beendest die Runde. Die anderen halten 30 Punkte, 25 Punkte sowie einen Joker Zieh Vier und eine 9 (59 Punkte). Du bekommst <b>114 Punkte</b> für diese Runde.",
  rule2_h3="2. Jeder zählt sein Blatt — die verbreitete Hausregel",
  rule2_p="Hier punktet niemand über fremde Karten: Jeder schreibt sich an, was ihm <strong>selbst auf der Hand</strong> geblieben ist, und wer rausgekommen ist, bekommt null. Wer das Limit zuerst überschreitet, ist raus, und die <strong>niedrigste Punktzahl</strong> gewinnt. Dieselbe Zahl ist hier keine Zielmarke, sondern eine Gefahrenlinie — der Balken auf den Karten füllt sich entsprechend.",
  how_h2="So funktioniert es",
  how_intro="Er ersetzt den Zettel mit der UNO-Punktetabelle: eine Spalte pro Spieler wie gehabt, nur das Rechnen übernimmt er.",
  how_steps=["Auf die Namen auf den Karten tippen und die Mitspieler eintragen.",
             "Zählweise und Punktelimit wählen — voreingestellt sind 500.",
             "Am Rundenende <strong>den Spieler antippen, der rausgekommen ist</strong>.",
             "Die Restpunkte der anderen eintippen — oder mit <strong>„Karten zählen“</strong> Karte für Karte abzählen.",
             "<strong>„Runde speichern“</strong> — die Punkte landen auf den Karten und im Rundenverlauf."],
  how_p="Runde vertippt? Das <strong>×</strong> im Rundenverlauf löscht sie, und alle Summen rechnen sich sofort neu. Überschreitet jemand das Limit, endet das Spiel von selbst und nennt den Gewinner.",
  faq_h2="Häufige Fragen",
  faq=[("Wie zählt man bei UNO die Punkte?",
        "Am Rundenende zählt jede Karte, die noch auf einer Hand liegt: Zahlenkarten ihren Wert, Aussetzen, Richtungswechsel und Zieh Zwei je 20, Joker und Joker Zieh Vier je 50. Nach der offiziellen Regel bekommt der Spieler, der rausgekommen ist, alle diese Punkte; nach der verbreiteten Hausregel schreibt sich jeder sein eigenes Blatt an. Gespielt wird bis 500 Punkte."),
       ("Bis wie viel Punkte spielt man UNO?",
        "Offiziell endet das Spiel bei 500 Punkten. Hausregeln mit 200 oder 300 sind ebenso verbreitet — trag im Feld „Limit“ einfach eure Zahl ein, Rangliste und Endbildschirm richten sich danach."),
       ("Wie viele Punkte zählt ein Joker bei UNO?",
        "Joker und Joker Zieh Vier zählen beide 50 Punkte. Aussetzen, Richtungswechsel und Zieh Zwei je 20, Zahlenkarten ihren aufgedruckten Wert."),
       ("Bleiben die Punkte erhalten, wenn ich die Seite schließe?",
        "Ja. Die Punkte liegen im Browser: Tab schließen und auf demselben Gerät zurückkommen — das Spiel läuft weiter, wo ihr aufgehört habt."),
       ("Kann ich eine falsch eingetragene Runde korrigieren?",
        "Ja. Das ×-Symbol im Rundenverlauf löscht die Runde, und alle Summen werden sofort neu berechnet. Namen lassen sich auch mitten im Spiel ändern."),
       ("Für wie viele Spieler ist die Tabelle?",
        "Diese Punktetabelle ist für 4 Spieler gebaut — die Runde, in der UNO am häufigsten gespielt wird."),
       ("Ist das kostenlos? Brauche ich ein Konto?",
        "Kostenlos und ohne Konto. Seite öffnen und loslegen; am Handy lässt sie sich zum Startbildschirm hinzufügen und wie eine App benutzen."),
       ("Läuft das auf iPhone und Android?",
        "Ja. Es läuft in jedem Handy-Browser, und über Safari oder Chrome lässt es sich zum Startbildschirm hinzufügen und wie eine App öffnen. Aus einem Store muss nichts installiert werden.")],
  foot_src="Open Source", foot_link="Quellcode auf GitHub",
  trademark="UNO ist eine eingetragene Marke von Mattel. Dies ist eine unabhängige Punktetabelle ohne Verbindung zu Mattel.",
)

L["es"] = dict(
  h1="Marcador de UNO",
  dir="es", label="ES", native="Español", locale="es_ES",
  title="Marcador de UNO — Contador de puntos y calculadora gratis online",
  desc="Marcador de UNO gratis para 4 jugadores. Toca las cartas que quedan y suma los puntos solo: rondas, clasificación y la carrera a 500 en una pantalla.",
  lead="Marcador para partidas de UNO a cuatro. Toca las cartas que quedan en la mano y deja que sume él.",
  og_tagline="Toca las cartas que quedan<br>y deja que sume él.",
  noscript="El marcador necesita JavaScript para funcionar. Aun así puedes leer abajo las reglas de puntuación del UNO.",
  cards_h2="Valor de las cartas de UNO",
  cards_p1="Lo que decide una ronda son las cartas que <strong>quedan en la mano</strong> de cada jugador al terminarla. Los valores oficiales del UNO:",
  col_card="Carta", col_points="Puntos",
  cards_rows=[("Cartas numéricas 0 – 9","El número impreso"),("Salta","20"),
              ("Cambio de sentido","20"),("Roba dos","20"),
              ("Comodín","50"),("Comodín +4","50")],
  cards_p2="Al pulsar <strong>“Contar cartas”</strong> estos valores aparecen como un teclado: tocas carta por carta y el total se va formando solo, sin sumar un puñado de cartas de cabeza.",
  rules_h2="Cómo se puntúa en UNO: las dos reglas más usadas",
  rules_intro="Circulan dos convenciones y las dos están soportadas. Elige la vuestra en el menú <strong>“Recuento”</strong> de arriba — la clasificación, la barra de progreso y la pantalla final se ajustan a esa elección.",
  rule1_h3="1. El ganador suma — la regla oficial",
  rule1_p="Quien termina la ronda primero se anota los puntos de todas las cartas que quedan en las otras tres manos, <strong>en su propia casilla</strong>. Los demás no puntúan esa ronda. Gana la partida quien llegue primero a 500 puntos.",
  rule1_ex="<b>Ejemplo:</b> terminas tú la ronda. Los demás se quedan con 30 puntos, 25 puntos y un Comodín +4 más un 9 (59 puntos). Te llevas <b>114 puntos</b> en esa ronda.",
  rule2_h3="2. Cada uno suma su mano — la regla de casa habitual",
  rule2_p="Aquí nadie puntúa con las cartas ajenas: cada jugador anota en <strong>su propia casilla</strong> lo que le ha quedado en la mano, y quien se ha quedado sin cartas suma cero. El primero en pasar el límite queda fuera y gana la <strong>puntuación más baja</strong>. Ese número no es una meta sino una línea de peligro, y la barra de cada carta se llena en consecuencia.",
  how_h2="Cómo se usa",
  how_intro="Sustituye a la hoja de puntuación de UNO en papel: las mismas columnas, una por jugador, pero las sumas las hace él.",
  how_steps=["Toca los nombres de las cartas y escribe los jugadores.",
             "Elige la regla de recuento y el límite de puntos — 500 por defecto.",
             "Al acabar la ronda, toca <strong>al jugador que la terminó</strong>.",
             "Escribe lo que les queda a los demás o usa <strong>“Contar cartas”</strong> para contarlas una a una.",
             "<strong>“Guardar ronda”</strong> — los puntos pasan a las cartas y al historial."],
  how_p="¿Ronda mal anotada? La <strong>×</strong> del historial la borra y todos los totales se recalculan al instante. Cuando alguien cruza el límite la partida termina sola y anuncia al ganador.",
  faq_h2="Preguntas frecuentes",
  faq=[("¿Cómo se cuentan los puntos en el UNO?",
        "Al terminar la ronda, cada carta que sigue en una mano vale puntos: las numéricas su número, Salta, Cambio de sentido y Roba dos 20 cada una, Comodín y Comodín +4 50 cada una. Con la regla oficial, quien se quedó sin cartas se lleva todos esos puntos; con la regla de casa habitual, cada uno anota los de su propia mano. La partida llega hasta 500 puntos."),
       ("¿Hasta cuántos puntos se juega al UNO?",
        "La regla oficial termina la partida en 500 puntos. También son comunes las reglas de casa de 200 o 300 — escribe vuestro número en la casilla “Límite” y la clasificación y la pantalla final se ajustan."),
       ("¿Cuántos puntos vale un comodín en UNO?",
        "El Comodín y el Comodín +4 valen 50 puntos cada uno. Salta, Cambio de sentido y Roba dos valen 20, y las cartas numéricas su número impreso."),
       ("¿Se pierden los puntos al cerrar la página?",
        "No. Los puntos se guardan en el navegador: cierras la pestaña y, al volver desde el mismo dispositivo, la partida sigue donde la dejaste."),
       ("¿Puedo corregir una ronda mal anotada?",
        "Sí. El botón × del historial borra esa ronda y todos los totales se recalculan al momento. También puedes cambiar los nombres a mitad de partida."),
       ("¿Para cuántos jugadores es?",
        "Este marcador está hecho para 4 jugadores — la mesa en la que más se juega al UNO."),
       ("¿Es gratis? ¿Hace falta cuenta?",
        "Es gratis y sin cuenta. Abres la página y a jugar; en el móvil puedes añadirla a la pantalla de inicio y usarla como una app."),
       ("¿Funciona en iPhone y Android?",
        "Sí. Funciona en cualquier navegador del móvil, y desde Safari o Chrome puedes añadirlo a la pantalla de inicio para abrirlo como una app. No hay que instalar nada de ninguna tienda.")],
  foot_src="Código abierto", foot_link="Ver el código en GitHub",
  trademark="UNO es una marca registrada de Mattel. Este es un marcador independiente sin relación con Mattel.",
)

ORDER = ["en", "tr", "de", "es"]

# One small card per row of the values table. Decorative: the row text carries
# the meaning, so the glyphs are hidden from assistive tech.
SKIP_SVG = ('<svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="6.2" fill="none" '
            'stroke="currentColor" stroke-width="2.6"/><path d="M5.6 14.4 14.4 5.6" stroke="currentColor" '
            'stroke-width="2.6" stroke-linecap="round"/></svg>')
REVERSE_SVG = ('<svg viewBox="0 0 20 20" aria-hidden="true" fill="currentColor">'
               '<path d="M3 7.5h9.5V4l4.5 5-4.5 5v-3.5H3z"/><path d="M17 14.5H7.5V18L3 13l4.5-5v3.5H17z" opacity=".55"/></svg>')
GLYPHS = [
  '<span class="cg" style="--g:var(--c4)" aria-hidden="true"><i>7</i></span>',
  '<span class="cg" style="--g:var(--c1)" aria-hidden="true"><i>%s</i></span>' % SKIP_SVG,
  '<span class="cg" style="--g:var(--c3)" aria-hidden="true"><i>%s</i></span>' % REVERSE_SVG,
  '<span class="cg" style="--g:var(--c2)" aria-hidden="true"><i>+2</i></span>',
  '<span class="cg wild" aria-hidden="true"><i></i></span>',
  '<span class="cg wild" aria-hidden="true"><i>+4</i></span>',
]
FONTS = ("https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800"
         "&family=DM+Mono:wght@400;500&family=Instrument+Sans:wght@400;500;600;700&display=swap")

def url_for(code):
    d = L[code]["dir"]
    return SITE + (d + "/" if d else "")

def build(code):
    c = L[code]
    base = "../" if c["dir"] else ""
    url = url_for(code)

    alts = "\n".join(
        '<link rel="alternate" hreflang="%s" href="%s">' % (o, url_for(o)) for o in ORDER)
    alts += '\n<link rel="alternate" hreflang="x-default" href="%s">' % SITE

    # nav links stay relative so the site survives a move to another host or
    # subpath; hreflang below stays absolute, as search engines require.
    def rel(o):
        d = L[o]["dir"]
        return (base + d + "/") if d else (base or "./")

    switcher = "".join(
        '<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (
            rel(o), o, o, ' aria-current="page"' if o == code else "", L[o]["label"])
        for o in ORDER)

    rows = "".join("<tr><td>%s%s</td><td>%s</td></tr>" % (GLYPHS[k], r[0], r[1])
                   for k, r in enumerate(c["cards_rows"]))
    steps = "".join("<li>%s</li>" % s for s in c["how_steps"])
    faq_html = "\n".join("        <div class=\"qa\"><h3>%s</h3>\n        <p>%s</p></div>" % qa for qa in c["faq"])

    ld = json.dumps([
      {"@context":"https://schema.org","@type":"WebApplication","name":c["h1"],
       "alternateName":"UNO Scoreboard","url":url,"applicationCategory":"GameApplication","operatingSystem":"Web",
       "inLanguage":code,"description":c["desc"],
       "image":SITE + "og-%s.png" % code,"screenshot":SITE + "og-%s.png" % code,
       "isAccessibleForFree":True,"browserRequirements":"Requires JavaScript",
       "dateModified":LASTMOD,
       "offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},
       "author":{"@type":"Person","name":AUTHOR,"url":AUTHOR_URL}},
      {"@context":"https://schema.org","@type":"FAQPage","inLanguage":code,
       "mainEntity":[{"@type":"Question","name":q,
                      "acceptedAnswer":{"@type":"Answer","text":a}} for q,a in c["faq"]]},
    ], ensure_ascii=False, indent=2)

    og = base + ("og-%s.png" % code)

    return """<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="google-site-verification" content="--69Ku6Po7zBazGgv_LEvgv2dXKL4c4W4TKJ2RplYC0">
<meta name="author" content="{author}">
<meta name="theme-color" content="#EFEEF4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#131019" media="(prefers-color-scheme: dark)">

<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
<meta property="og:site_name" content="UNO Scoreboard">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}{ogfile}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{h1}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}{ogfile}">
<meta name="twitter:creator" content="{twitter}">

<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{base}apple-touch-icon.png">
<link rel="manifest" href="{base}assets/manifest-{code}.webmanifest">
<meta name="application-name" content="UNO Scoreboard">
<meta name="apple-mobile-web-app-title" content="UNO">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{fonts}">
<link rel="stylesheet" href="{base}assets/app.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

<div class="langbar"><nav class="langs" aria-label="Language">{switcher}</nav></div>

<header class="hero">
  <h1 data-static>{h1}<span class="suitdots" aria-hidden="true"><i style="background:var(--i1)"></i><i style="background:var(--i2)"></i><i style="background:var(--i3)"></i><i style="background:var(--i4)"></i></span></h1>
  <p class="lead">{lead}</p>
</header>

<noscript><div class="noscript"><p>{noscript}</p></div></noscript>

<div id="app"></div>

<main class="prose">
  <article>
    <section id="cards">
      <h2>{cards_h2}</h2>
      <p>{cards_p1}</p>
      <table>
        <thead><tr><th scope="col">{col_card}</th><th scope="col">{col_points}</th></tr></thead>
        <tbody>{rows}</tbody>
      </table>
      <p>{cards_p2}</p>
    </section>

    <section id="rules">
      <h2>{rules_h2}</h2>
      <p>{rules_intro}</p>
      <h3>{rule1_h3}</h3>
      <p>{rule1_p}</p>
      <p class="example">{rule1_ex}</p>
      <h3>{rule2_h3}</h3>
      <p>{rule2_p}</p>
    </section>

    <section id="how">
      <h2>{how_h2}</h2>
      <p>{how_intro}</p>
      <ol>{steps}</ol>
      <p>{how_p}</p>
    </section>

    <section id="faq">
      <h2>{faq_h2}</h2>
{faq_html}
    </section>
  </article>
</main>

<footer class="sitefoot"><div>
  <span>{foot_src} · <a href="{repo}">{foot_link}</a></span>
  <span><a href="{author_url}">{author}</a></span>
  <span class="tm">{trademark}</span>
</div></footer>

<script src="{base}assets/app.js"></script>
</body>
</html>
""".format(code=code, base=base, url=url, site=SITE, ogfile=og.replace(base, ""),
           fonts=FONTS, alts=alts, switcher=switcher, rows=rows, steps=steps,
           faq_html=faq_html, ld=ld, author=AUTHOR, author_url=AUTHOR_URL, twitter=TWITTER, repo=REPO, **c)

def manifest(code):
    c = L[code]
    return json.dumps({
      "name": "UNO Scoreboard", "short_name": "UNO", "description": c["desc"],
      "lang": code, "dir": "ltr", "start_url": url_for(code), "scope": SITE,
      "display": "standalone", "orientation": "portrait",
      "background_color": "#131019", "theme_color": "#131019",
      "categories": ["games", "utilities"],
      "icons": [
        {"src": SITE + "icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": SITE + "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": SITE + "icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
      ],
    }, ensure_ascii=False, indent=2)

def sitemap():
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for code in ORDER:
        out.append("  <url>")
        out.append("    <loc>%s</loc>" % url_for(code))
        for o in ORDER:
            out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (o, url_for(o)))
        out.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % SITE)
        out.append("    <lastmod>%s</lastmod>" % LASTMOD)
        out.append("    <changefreq>monthly</changefreq>")
        out.append("    <priority>%s</priority>" % ("1.0" if code == "en" else "0.9"))
        out.append("  </url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"

def w(path, text):
    d = os.path.dirname(path)
    if d and not os.path.isdir(d): os.makedirs(d)
    io.open(path, "w", encoding="utf-8").write(text)
    print("  %-42s %6d bytes" % (path, len(text.encode("utf-8"))))

if __name__ == "__main__":
    print("building %d languages" % len(ORDER))
    for code in ORDER:
        d = L[code]["dir"]
        w(os.path.join(d, "index.html") if d else "index.html", build(code))
        w("assets/manifest-%s.webmanifest" % code, manifest(code))
    w("sitemap.xml", sitemap())
    w("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % SITE)
    print("done")
