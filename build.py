#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Builds one static page per language from the content below.

Adding a language: add an entry here and a matching STRINGS block in
assets/app.js, then run `python3 build.py`. Everything else — hreflang
cluster, sitemap, manifests, language switcher, structured data, llms.txt —
follows automatically.

`python3 build.py --og-json` prints the strings the image renderer needs
(tools/render-images.js) and writes nothing.
"""
import html, io, json, os, re, sys

SITE = "https://mucahitgurbuz.github.io/uno-puan-masasi/"
REPO = "https://github.com/mucahitgurbuz/uno-puan-masasi"
AUTHOR, AUTHOR_URL, TWITTER = "Mücahit Gürbüz", "https://mucahitgurbuz.dev", "@Sosyal_Muhendis"
AUTHOR_SAME = ["https://github.com/mucahitgurbuz", "https://x.com/Sosyal_Muhendis"]
PUBLISHED, LASTMOD = "2026-08-23", "2026-12-08"
INK = "#17141F"

MONTHS = dict(
  en=["January","February","March","April","May","June","July","August","September","October","November","December"],
  tr=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"],
  de=["Januar","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"],
  es=["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"],
)

L = {}

L["en"] = dict(
  h1="UNO Scoreboard", short="UNO Score",
  dir="", label="EN", native="English", locale="en_US",
  title="UNO Scoreboard — Free Score Keeper & Points Calculator",
  desc="Free UNO score keeper for 4 players. Tap the cards left in each hand and it adds the points, tracks every round and shows who's closest to 500. No sign-up.",
  lead="The score sheet for four-player UNO. Tap the cards left in each hand — it does the adding.",
  og_tagline="Tap the cards left in each hand.<br>It does the adding.",
  skip="Skip to the scoreboard", a_lang="Language", a_scores="Scores", a_history="Round history", a_toc="On this page",
  noscript="The scoreboard needs JavaScript to run. You can still read the UNO scoring rules below.",
  nav=["At a glance", "Card values", "Scoring rules", "How to use it", "FAQ"],
  glance_h2="UNO scoring at a glance",
  glance_p="In UNO, a round ends when one player plays their last card. That player <strong>scores the cards left in everyone else's hands</strong>: number cards count their face value, Skip, Reverse and Draw Two count 20 each, and Wild and Wild Draw Four count 50 each. The first player to reach <strong>500 points</strong> wins the game.",
  facts=[("Who scores", "The player who goes out"),
         ("Card values", "0–9 face value · action cards 20 · Wilds 50"),
         ("The game ends", "When someone reaches 500 points")],
  cards_h2="UNO card values",
  cards_p1="A round is decided by the cards <strong>still in everyone's hands</strong> when it ends. These are the values in Mattel's official rules:",
  col_card="Card", col_points="Points",
  cards_rows=[("Number cards 0–9", "Face value", ""), ("Skip", "20", ""), ("Reverse", "20", ""),
              ("Draw Two", "20", ""), ("Wild", "50", ""), ("Wild Draw Four", "50", ""),
              ("Wild Swap Hands · blank Wild", "40", "Newer decks only")],
  cards_p2="Newer decks add a Wild Swap Hands card and three blank Wilds you can write your own rule on. Most rule sheets count them as <strong>40 points</strong> and a few editions print 50 — go by the sheet in your box. In the scoreboard every one of these cards is a key: tap each card left in a hand and the total builds itself.",
  rules_h2="How UNO scoring works: the two official ways",
  rules_intro="Mattel's rule sheet describes two ways to keep score, and this scoreboard supports both. Pick yours under <strong>Players &amp; rules</strong> — the standings, the progress bars and the end of the game all follow it.",
  rule1_tag="Standard rule", rule1_h3="Winner collects",
  rule1_p="The player who goes out takes the points of every card left in the other three hands, <strong>all of it in their own column</strong>. Nobody else scores that round. The first player to reach 500 wins the game.",
  rule1_ex="<b>Example:</b> you go out. The others are holding 30 points, 25 points, and a Wild Draw Four plus a 9 (59 points). You score <b>114 points</b> for the round.",
  rule2_tag="Alternative rule", rule2_h3="Everyone counts their own",
  rule2_p="Nobody scores off anyone else's cards: each player adds what is left in <strong>their own hand</strong> to their own column, and whoever went out adds zero. When one player reaches 500, the player with the <strong>lowest score</strong> wins. The number is a line to stay under instead of a target, and the bar on each card fills accordingly.",
  rule2_ex="<b>Example:</b> you go out and add 0. The player left holding a Wild and a 7 adds <b>57 points</b> to their own total — points nobody wants.",
  how_h2="How to use the scoreboard",
  how_intro="It replaces the paper UNO score sheet: one column per player, with the adding done for you.",
  how_steps=["Open <strong>Players &amp; rules</strong>, type the four names and choose the scoring rule and the points you play to — 500 by default.",
             "When a round ends, tap <strong>Score round</strong>.",
             "Tap <strong>the player who went out</strong>.",
             "For each of the other three, tap every card left in their hand — or type the total if you have already added it up.",
             "Tap <strong>Save round</strong>. The points land on the cards and in the round history."],
  how_p="Entered a round wrong? Tap <strong>Undo</strong> right after saving, or delete it from the round history with <strong>×</strong> — every total recalculates on the spot. <strong>Show everyone</strong> turns the screen into a full-screen scoreboard to pass around the table. When someone reaches the goal the game ends by itself and names the winner.",
  faq_h2="Frequently asked questions",
  faq=[("How do you keep score in UNO?",
        "When a round ends, every card still in a hand is worth points: number cards their face value, Skip, Reverse and Draw Two 20 each, Wild and Wild Draw Four 50 each. Under the standard rule the player who went out collects all of it; under the alternative rule everyone writes down their own. The game runs to 500 points."),
       ("How many points does a game of UNO go to?",
        "The official rules end the game at 500 points. Shorter games to 200 or 300 are common house rules — set the number you play to under “Players & rules” and the standings and the end of the game follow it."),
       ("How many points is a Wild card in UNO?",
        "Wild and Wild Draw Four are 50 points each. Skip, Reverse and Draw Two are 20 each, and number cards count their face value."),
       ("How many points are Wild Swap Hands and the blank Wild cards?",
        "Most current rule sheets count Wild Swap Hands and the blank, customizable Wild cards as 40 points each. Some editions print 50, so check the sheet that came in your box. The card counter has a 40-point key for them."),
       ("Who wins UNO: the highest or the lowest score?",
        "It depends on the scoring rule. With standard scoring the player who goes out collects the points, so the first to 500 — the highest score — wins. With the alternative scoring everyone adds up their own leftover cards, so when someone reaches 500 the lowest score wins."),
       ("Do the scores survive closing the page?",
        "Yes. Scores are kept in your browser, so closing the tab and coming back on the same device picks the game up where you left it."),
       ("Can I fix a round I entered wrong?",
        "Yes. Tap Undo right after saving, or delete any round from the round history with ×; every total recalculates immediately. You can rename players mid-game too."),
       ("How many players does it handle?",
        "This scoreboard is built for 4 players — the table UNO is most often played at."),
       ("Is it free? Do I need an account?",
        "It is free and needs no account. Open the page and play; on a phone you can add it to your home screen and use it like an app."),
       ("Does it work on iPhone and Android?",
        "Yes. It runs in any phone browser, and from Safari or Chrome you can add it to your home screen and open it like an app. Nothing to install from a store.")],
  features=["Card counter: tap the cards left in a hand and the points add up",
            "Standard and alternative UNO scoring rules",
            "Adjustable goal: 500, 300, 200 or any number",
            "Round history with undo", "Full-screen scoreboard to show the table",
            "Works in English, Turkish, German and Spanish"],
  made_by="Made by", foot_link="Open source on GitHub", updated="Updated",
  trademark="UNO is a registered trademark of Mattel. This is an independent scoreboard with no affiliation to Mattel.",
)

L["tr"] = dict(
  h1="UNO Puan Masası", short="UNO Puan",
  dir="tr", label="TR", native="Türkçe", locale="tr_TR",
  title="UNO Puan Tablosu — Ücretsiz Online Puan Hesaplama",
  desc="4 kişilik UNO için ücretsiz puan tablosu. Elde kalan kartlara dokun, puanı kendisi hesaplasın; turları ve sıralamayı tek ekranda gör. Üyelik yok.",
  lead="4 kişilik UNO’nun puan cetveli. Elde kalan kartlara dokun, toplamayı o yapsın.",
  og_tagline="Elde kalan kartlara dokun,<br>toplamayı o yapsın.",
  skip="Puan tablosuna geç", a_lang="Dil", a_scores="Puanlar", a_history="Tur geçmişi", a_toc="Bu sayfada",
  noscript="Puan tablosunun çalışması için tarayıcında JavaScript’in açık olması gerekiyor. UNO puanlama kurallarını aşağıdan yine de okuyabilirsin.",
  nav=["Kısaca", "Kart puanları", "Sayım kuralları", "Nasıl kullanılır", "Sık sorulanlar"],
  glance_h2="Kısaca UNO’da puanlama",
  glance_p="UNO’da tur, bir oyuncu elindeki son kartı attığında biter. Turu bitiren oyuncu <strong>diğerlerinin elinde kalan kartların puanını alır</strong>: sayı kartları üzerindeki sayı kadar, Pas, Yön Değiştir ve +2 Çek 20’şer, Joker ve +4 Joker 50’şer puandır. <strong>500 puana</strong> ilk ulaşan oyunu kazanır.",
  facts=[("Puanı kim alır", "Turu bitiren oyuncu"),
         ("Kart değerleri", "0–9 üzerindeki sayı · aksiyon kartları 20 · Jokerler 50"),
         ("Oyun ne zaman biter", "Biri 500 puana ulaşınca")],
  cards_h2="UNO kart puanları",
  cards_p1="Bir tur bittiğinde puanı belirleyen şey, oyuncuların <strong>elinde kalan kartlardır</strong>. Mattel’in resmî kurallarındaki kart değerleri şöyle:",
  col_card="Kart", col_points="Puan",
  cards_rows=[("0–9 sayı kartları", "Üzerindeki sayı", ""), ("Pas · Skip", "20", ""),
              ("Yön Değiştir · Reverse", "20", ""), ("+2 Çek · Draw Two", "20", ""),
              ("Joker · Wild", "50", ""), ("+4 Joker · Wild Draw Four", "50", ""),
              ("El Değiştirme Jokeri · boş Joker", "40", "Yalnızca yeni destelerde")],
  cards_p2="Yeni destelerde bir El Değiştirme Jokeri ile üzerine kendi kuralını yazabildiğin üç boş Joker bulunur. Çoğu kural kâğıdında bunlar <strong>40 puandır</strong>, bazı baskılarda 50 yazar — kutundan çıkan kâğıda bak. Puan tablosunda bu kartların hepsi birer tuştur: elde kalan kartlara dokundukça toplam kendiliğinden birikir.",
  rules_h2="UNO’da puan nasıl tutulur? İki resmî yöntem",
  rules_intro="Mattel’in kural kâğıdı puan tutmanın iki yolunu anlatır; bu tablo ikisini de destekler. Hangisiyle oynadığını <strong>Oyuncular ve kurallar</strong> bölümünden seç — sıralama, ilerleme çubukları ve oyunun bitişi seçimine göre çalışır.",
  rule1_tag="Standart kural", rule1_h3="Kazanan toplar",
  rule1_p="Turu bitiren oyuncu, diğer üç oyuncunun elinde kalan bütün kartların puanını <strong>kendi hanesine</strong> yazar. Diğerleri o turdan puan almaz. 500 puana ilk ulaşan oyunu kazanır.",
  rule1_ex="<b>Örnek:</b> Turu sen bitirdin. Diğerlerinin elinde 30 puan, 25 puan ve bir +4 Joker ile 9’luk kart (59 puan) kaldı. O turdan <b>114 puan</b> alırsın.",
  rule2_tag="Alternatif kural", rule2_h3="Herkes kendi elini yazar",
  rule2_p="Bu yöntemde kimse başkasının kartından puan almaz: her oyuncu elinde kalanı <strong>kendi hanesine</strong> yazar, turu bitiren 0 yazar. Biri 500 puana ulaştığında oyunu <strong>en düşük puanlı</strong> oyuncu kazanır. Bu sayı burada hedef değil, altında kalınması gereken çizgidir; kartlardaki çubuk da ona göre dolar.",
  rule2_ex="<b>Örnek:</b> Turu sen bitirdin, hanene 0 yazılır. Elinde bir Joker ile 7’lik kalan oyuncu kendi hanesine <b>57 puan</b> yazar — kimsenin istemediği puanlar.",
  how_h2="Puan tablosu nasıl kullanılır?",
  how_intro="Kâğıt UNO puan cetvelinin yerini tutar: yine her oyuncuya bir sütun, ama toplama işini o yapar.",
  how_steps=["<strong>Oyuncular ve kurallar</strong> bölümünü aç, dört oyuncunun adını yaz; sayım kuralını ve kaç puana oynayacağınızı seç — varsayılan 500.",
             "Tur bitince <strong>Turu yaz</strong> düğmesine dokun.",
             "<strong>Turu bitiren oyuncuya</strong> dokun.",
             "Diğer üç oyuncu için elde kalan kartlara tek tek dokun — toplamı zaten hesapladıysan doğrudan yaz.",
             "<strong>Turu kaydet</strong> düğmesine dokun. Puanlar kartlara ve tur geçmişine işlenir."],
  how_p="Bir turu yanlış mı girdin? Kaydettikten hemen sonra <strong>Geri al</strong> düğmesine dokun ya da tur geçmişindeki <strong>×</strong> ile sil; bütün toplamlar anında yeniden hesaplanır. <strong>Herkese göster</strong>, ekranı masada elden ele dolaştırabileceğin tam ekran bir puan tablosuna çevirir. Biri hedefe ulaştığında oyun kendiliğinden biter ve kazananı söyler.",
  faq_h2="Sık sorulan sorular",
  faq=[("UNO’da puan nasıl hesaplanır?",
        "Tur bittiğinde oyuncuların elinde kalan her kart puan sayılır: 0–9 kartları üzerindeki sayı kadar, Pas, Yön Değiştir ve +2 Çek 20’şer, Joker ve +4 Joker 50’şer puan. Standart kuralda turu bitiren oyuncu bu puanların hepsini alır; alternatif kuralda ise herkes kendi elinde kalanı kendi hanesine yazar. Oyun 500 puana kadar sürer."),
       ("UNO kaç puana kadar oynanır?",
        "Resmî kurallarda oyun 500 puanda biter. Daha kısa oyunlar için 200 ya da 300 de yaygındır; kaç puana oynuyorsanız “Oyuncular ve kurallar” bölümüne yaz, sıralama ve oyunun bitişi ona göre çalışır."),
       ("UNO’da Joker kaç puan?",
        "Joker ve +4 Joker’in ikisi de 50 puandır. Pas, Yön Değiştir ve +2 Çek kartları 20’şer puan; sayı kartları ise üzerlerindeki değer kadar sayılır."),
       ("El Değiştirme Jokeri ve boş Joker kaç puan?",
        "Güncel kural kâğıtlarının çoğunda El Değiştirme Jokeri ve üzerine kural yazılabilen boş Jokerler 40’ar puandır. Bazı baskılarda 50 yazar; kutundan çıkan kâğıda bak. Kart sayacında bu kartlar için 40 puanlık bir tuş var."),
       ("UNO’yu en yüksek puan mı kazanır, en düşük puan mı?",
        "Sayım kuralına bağlı. Standart sayımda puanı turu bitiren oyuncu topladığı için 500’e ilk ulaşan, yani en yüksek puanlı oyuncu kazanır. Alternatif sayımda herkes kendi elinde kalanı yazar; biri 500’e ulaştığında en düşük puanlı oyuncu kazanır."),
       ("Puanlar sayfayı kapatınca kaybolur mu?",
        "Hayır. Puanlar tarayıcının kendi hafızasında tutulur; sekmeyi kapatıp aynı cihazdan geri döndüğünde oyun kaldığı yerden devam eder."),
       ("Yanlış girdiğim turu düzeltebilir miyim?",
        "Evet. Kaydettikten hemen sonra Geri al düğmesine dokunabilir ya da tur geçmişindeki × ile istediğin turu silebilirsin; bütün toplamlar anında yeniden hesaplanır. Oyuncu adlarını da oyunun ortasında değiştirebilirsin."),
       ("Kaç kişi oynayabilir?",
        "Bu tablo 4 oyuncu için tasarlandı — UNO’nun en yaygın oynandığı masa düzeni."),
       ("Ücretsiz mi, üyelik gerekiyor mu?",
        "Tamamen ücretsiz ve üyeliksiz. Sayfayı açman yeterli; telefonda ana ekrana ekleyip uygulama gibi de kullanabilirsin."),
       ("iPhone ve Android’de çalışıyor mu?",
        "Evet. Her telefon tarayıcısında çalışır; Safari ya da Chrome’dan ana ekrana ekleyip uygulama gibi açabilirsin. Mağazadan bir şey indirmen gerekmez.")],
  features=["Kart sayacı: elde kalan kartlara dokun, puan kendiliğinden toplansın",
            "Standart ve alternatif UNO sayım kuralları",
            "Ayarlanabilir hedef: 500, 300, 200 ya da istediğin sayı",
            "Geri alınabilir tur geçmişi", "Masaya göstermek için tam ekran puan tablosu",
            "Türkçe, İngilizce, Almanca ve İspanyolca"],
  made_by="Geliştiren:", foot_link="GitHub’da açık kaynak", updated="Güncelleme:",
  trademark="UNO, Mattel’in tescilli markasıdır. Bu araç bağımsız bir puan tablosudur; Mattel ile bir ilişkisi yoktur.",
)

L["de"] = dict(
  h1="UNO Punktezähler", short="UNO Punkte",
  dir="de", label="DE", native="Deutsch", locale="de_DE",
  title="UNO Punktezähler — Punkte zählen & Punktetabelle, kostenlos",
  desc="Kostenloser UNO-Punktezähler für 4 Spieler. Restkarten antippen, die Punkte rechnet er selbst – mit Rundenverlauf und Rangliste bis 500. Ohne Anmeldung.",
  lead="Der Punktezettel für UNO zu viert. Restkarten antippen – das Rechnen übernimmt er.",
  og_tagline="Restkarten antippen.<br>Das Rechnen übernimmt er.",
  skip="Zur Punktetabelle springen", a_lang="Sprache", a_scores="Punktestand", a_history="Rundenverlauf", a_toc="Auf dieser Seite",
  noscript="Für die Punktetabelle muss JavaScript aktiviert sein. Die UNO-Punkteregeln kannst du trotzdem unten nachlesen.",
  nav=["Kurz erklärt", "Kartenwerte", "Zählweisen", "So geht’s", "Häufige Fragen"],
  glance_h2="UNO-Wertung auf einen Blick",
  glance_p="Bei UNO endet eine Runde, sobald jemand seine letzte Karte ablegt. Dieser Spieler <strong>bekommt die Punkte aller Karten, die die anderen noch auf der Hand haben</strong>: Zahlenkarten zählen ihren aufgedruckten Wert, Aussetzen, Richtungswechsel und Zieh Zwei je 20, Joker und Joker Zieh Vier je 50. Wer zuerst <strong>500 Punkte</strong> erreicht, gewinnt das Spiel.",
  facts=[("Wer punktet", "Wer die Runde beendet"),
         ("Kartenwerte", "0–9 Zahlenwert · Aktionskarten 20 · Joker 50"),
         ("Spielende", "Sobald jemand 500 Punkte erreicht")],
  cards_h2="UNO Kartenwerte",
  cards_p1="Über die Punkte einer Runde entscheiden die Karten, die den Mitspielern am Ende <strong>auf der Hand bleiben</strong>. Das sind die Werte aus der offiziellen Mattel-Anleitung:",
  col_card="Karte", col_points="Punkte",
  cards_rows=[("Zahlenkarten 0–9", "Aufgedruckte Zahl", ""), ("Aussetzen", "20", ""),
              ("Richtungswechsel", "20", ""), ("Zieh Zwei", "20", ""),
              ("Joker", "50", ""), ("Joker Zieh Vier", "50", ""),
              ("Tausch-Joker · Blanko-Joker", "40", "Nur in neueren Decks")],
  cards_p2="Neuere Decks enthalten einen Tausch-Joker und drei Blanko-Joker für eigene Regeln. Die meisten Anleitungen zählen sie mit <strong>40 Punkten</strong>, manche Ausgaben mit 50 – maßgeblich ist die Anleitung aus eurer Schachtel. Im Punktezähler ist jede dieser Karten eine Taste: Karte für Karte antippen, die Summe wächst von selbst.",
  rules_h2="Wie wird bei UNO gezählt? Die zwei offiziellen Zählweisen",
  rules_intro="Die Mattel-Anleitung beschreibt zwei Zählweisen, und beide werden unterstützt. Unter <strong>Spieler &amp; Regeln</strong> wählst du eure – Rangliste, Fortschrittsbalken und Spielende richten sich danach.",
  rule1_tag="Standardregel", rule1_h3="Gewinner sammelt",
  rule1_p="Wer die Runde zuerst beendet, schreibt sich die Punkte aller Karten gut, die den anderen drei <strong>auf der Hand bleiben</strong>. Die übrigen gehen leer aus. Wer zuerst 500 Punkte erreicht, gewinnt das Spiel.",
  rule1_ex="<b>Beispiel:</b> Du beendest die Runde. Die anderen halten 30 Punkte, 25 Punkte sowie einen Joker Zieh Vier und eine 9 (59 Punkte). Du bekommst <b>114 Punkte</b> für diese Runde.",
  rule2_tag="Alternative Regel", rule2_h3="Jeder zählt sein Blatt",
  rule2_p="Hier punktet niemand über fremde Karten: Jeder schreibt sich an, was ihm <strong>selbst auf der Hand</strong> geblieben ist, und wer rausgekommen ist, notiert null. Erreicht jemand 500 Punkte, gewinnt die <strong>niedrigste Punktzahl</strong>. Die Zahl ist hier keine Zielmarke, sondern eine Linie, unter der man bleiben will – der Balken auf den Karten füllt sich entsprechend.",
  rule2_ex="<b>Beispiel:</b> Du beendest die Runde und notierst 0. Wer noch einen Joker und eine 7 hält, schreibt sich <b>57 Punkte</b> an – Punkte, die niemand haben will.",
  how_h2="So benutzt du den Punktezähler",
  how_intro="Er ersetzt den Zettel mit der UNO-Punktetabelle: eine Spalte pro Spieler wie gehabt, nur das Rechnen übernimmt er.",
  how_steps=["<strong>Spieler &amp; Regeln</strong> öffnen, die vier Namen eintragen und Zählweise sowie Punkteziel wählen – voreingestellt sind 500.",
             "Am Rundenende auf <strong>Runde eintragen</strong> tippen.",
             "<strong>Den Spieler antippen, der rausgekommen ist</strong>.",
             "Für die anderen drei jede Restkarte antippen – oder die Summe eintippen, wenn ihr schon gerechnet habt.",
             "Auf <strong>Runde speichern</strong> tippen. Die Punkte landen auf den Karten und im Rundenverlauf."],
  how_p="Runde vertippt? Direkt nach dem Speichern auf <strong>Rückgängig</strong> tippen oder sie im Rundenverlauf mit <strong>×</strong> löschen – alle Summen rechnen sich sofort neu. <strong>Allen zeigen</strong> macht aus dem Bildschirm eine Punktetafel im Vollbild, die man am Tisch herumreichen kann. Erreicht jemand das Ziel, endet das Spiel von selbst und nennt den Gewinner.",
  faq_h2="Häufige Fragen",
  faq=[("Wie zählt man bei UNO die Punkte?",
        "Am Rundenende zählt jede Karte, die noch auf einer Hand liegt: Zahlenkarten ihren Wert, Aussetzen, Richtungswechsel und Zieh Zwei je 20, Joker und Joker Zieh Vier je 50. Nach der Standardregel bekommt der Spieler, der rausgekommen ist, alle diese Punkte; nach der alternativen Regel schreibt sich jeder sein eigenes Blatt an. Gespielt wird bis 500 Punkte."),
       ("Bis wie viel Punkte spielt man UNO?",
        "Offiziell endet das Spiel bei 500 Punkten. Kürzere Partien bis 200 oder 300 sind als Hausregel verbreitet – trag eure Zahl unter „Spieler & Regeln“ ein, Rangliste und Spielende richten sich danach."),
       ("Wie viele Punkte zählt ein Joker bei UNO?",
        "Joker und Joker Zieh Vier zählen beide 50 Punkte. Aussetzen, Richtungswechsel und Zieh Zwei je 20, Zahlenkarten ihren aufgedruckten Wert."),
       ("Wie viele Punkte zählen Tausch-Joker und Blanko-Joker?",
        "Die meisten aktuellen Anleitungen zählen den Tausch-Joker und die beschreibbaren Blanko-Joker mit je 40 Punkten. Manche Ausgaben nennen 50 – schau in die Anleitung aus eurer Schachtel. Der Kartenzähler hat dafür eine 40-Punkte-Taste."),
       ("Gewinnt bei UNO die höchste oder die niedrigste Punktzahl?",
        "Das hängt von der Zählweise ab. Bei der Standardwertung sammelt der Rundengewinner die Punkte, also gewinnt, wer zuerst 500 hat – die höchste Punktzahl. Bei der alternativen Wertung zählt jeder seine eigenen Restkarten; erreicht jemand 500, gewinnt die niedrigste Punktzahl."),
       ("Bleiben die Punkte erhalten, wenn ich die Seite schließe?",
        "Ja. Die Punkte liegen im Browser: Tab schließen und auf demselben Gerät zurückkommen — das Spiel läuft weiter, wo ihr aufgehört habt."),
       ("Kann ich eine falsch eingetragene Runde korrigieren?",
        "Ja. Direkt nach dem Speichern hilft „Rückgängig“, und im Rundenverlauf löscht das × jede Runde; alle Summen werden sofort neu berechnet. Namen lassen sich auch mitten im Spiel ändern."),
       ("Für wie viele Spieler ist die Tabelle?",
        "Diese Punktetabelle ist für 4 Spieler gebaut — die Runde, in der UNO am häufigsten gespielt wird."),
       ("Ist das kostenlos? Brauche ich ein Konto?",
        "Kostenlos und ohne Konto. Seite öffnen und loslegen; am Handy lässt sie sich zum Startbildschirm hinzufügen und wie eine App benutzen."),
       ("Läuft das auf iPhone und Android?",
        "Ja. Es läuft in jedem Handy-Browser, und über Safari oder Chrome lässt es sich zum Startbildschirm hinzufügen und wie eine App öffnen. Aus einem Store muss nichts installiert werden.")],
  features=["Kartenzähler: Restkarten antippen, die Punkte addieren sich von selbst",
            "Standard- und alternative UNO-Zählweise",
            "Frei wählbares Ziel: 500, 300, 200 oder jede andere Zahl",
            "Rundenverlauf mit Rückgängig", "Vollbild-Punktetafel für den ganzen Tisch",
            "Auf Deutsch, Englisch, Türkisch und Spanisch"],
  made_by="Entwickelt von", foot_link="Open Source auf GitHub", updated="Aktualisiert:",
  trademark="UNO ist eine eingetragene Marke von Mattel. Dies ist eine unabhängige Punktetabelle ohne Verbindung zu Mattel.",
)

L["es"] = dict(
  h1="Marcador de UNO", short="UNO Puntos",
  dir="es", label="ES", native="Español", locale="es_ES",
  title="Marcador de UNO — Contador de puntos gratis y online",
  desc="Marcador de UNO gratis para 4 jugadores. Toca las cartas que quedan y suma los puntos solo: rondas, clasificación y quién se acerca a 500. Sin registro.",
  lead="La hoja de puntos para UNO a cuatro. Toca las cartas que quedan en cada mano y él hace las sumas.",
  og_tagline="Toca las cartas que quedan<br>y él hace las sumas.",
  skip="Ir al marcador", a_lang="Idioma", a_scores="Puntuaciones", a_history="Historial de rondas", a_toc="En esta página",
  noscript="El marcador necesita JavaScript para funcionar. Aun así puedes leer abajo las reglas de puntuación del UNO.",
  nav=["En resumen", "Valor de las cartas", "Reglas de recuento", "Cómo se usa", "Preguntas"],
  glance_h2="La puntuación del UNO, de un vistazo",
  glance_p="En UNO, la ronda termina cuando un jugador juega su última carta. Ese jugador <strong>se anota las cartas que quedan en las manos de los demás</strong>: las numéricas valen su número, Salta, Cambio de sentido y Roba dos valen 20 cada una, y Comodín y Comodín +4 valen 50 cada una. Gana la partida quien llega primero a <strong>500 puntos</strong>.",
  facts=[("Quién puntúa", "Quien se queda sin cartas"),
         ("Valor de las cartas", "0–9 su número · cartas de acción 20 · Comodines 50"),
         ("Fin de la partida", "Cuando alguien llega a 500 puntos")],
  cards_h2="Valor de las cartas de UNO",
  cards_p1="Lo que decide una ronda son las cartas que <strong>quedan en la mano</strong> de cada jugador al terminarla. Estos son los valores de las reglas oficiales de Mattel:",
  col_card="Carta", col_points="Puntos",
  cards_rows=[("Cartas numéricas 0–9", "El número impreso", ""), ("Salta", "20", ""),
              ("Cambio de sentido", "20", ""), ("Roba dos", "20", ""),
              ("Comodín", "50", ""), ("Comodín +4", "50", ""),
              ("Comodín Cambio de manos · Comodín en blanco", "40", "Solo en barajas nuevas")],
  cards_p2="Las barajas nuevas traen un Comodín Cambio de manos y tres Comodines en blanco para escribir tu propia regla. La mayoría de las hojas de reglas les dan <strong>40 puntos</strong> y algunas ediciones 50 — manda la hoja que venía en tu caja. En el marcador cada una de estas cartas es una tecla: tocas carta por carta y el total se va formando solo.",
  rules_h2="Cómo se puntúa en UNO: las dos formas oficiales",
  rules_intro="La hoja de reglas de Mattel describe dos formas de llevar la cuenta y el marcador admite las dos. Elige la vuestra en <strong>Jugadores y reglas</strong> — la clasificación, las barras de progreso y el final de la partida se ajustan a esa elección.",
  rule1_tag="Regla estándar", rule1_h3="El ganador suma",
  rule1_p="Quien termina la ronda primero se anota los puntos de todas las cartas que quedan en las otras tres manos, <strong>en su propia casilla</strong>. Los demás no puntúan esa ronda. Gana la partida quien llegue primero a 500 puntos.",
  rule1_ex="<b>Ejemplo:</b> terminas tú la ronda. Los demás se quedan con 30 puntos, 25 puntos y un Comodín +4 más un 9 (59 puntos). Te llevas <b>114 puntos</b> en esa ronda.",
  rule2_tag="Regla alternativa", rule2_h3="Cada uno suma su mano",
  rule2_p="Aquí nadie puntúa con las cartas ajenas: cada jugador anota en <strong>su propia casilla</strong> lo que le ha quedado en la mano, y quien se ha quedado sin cartas anota cero. Cuando alguien llega a 500, gana la <strong>puntuación más baja</strong>. Ese número no es una meta sino una línea que conviene no cruzar, y la barra de cada carta se llena en consecuencia.",
  rule2_ex="<b>Ejemplo:</b> terminas tú la ronda y anotas 0. Quien se queda con un Comodín y un 7 suma <b>57 puntos</b> a su casilla — puntos que nadie quiere.",
  how_h2="Cómo se usa el marcador",
  how_intro="Sustituye a la hoja de puntuación de UNO en papel: las mismas columnas, una por jugador, pero las sumas las hace él.",
  how_steps=["Abre <strong>Jugadores y reglas</strong>, escribe los cuatro nombres y elige la regla de recuento y a cuántos puntos jugáis — 500 por defecto.",
             "Al acabar una ronda, toca <strong>Anotar ronda</strong>.",
             "Toca <strong>al jugador que la terminó</strong>.",
             "Para cada uno de los otros tres, toca las cartas que le quedan en la mano — o escribe el total si ya lo habéis sumado.",
             "Toca <strong>Guardar ronda</strong>. Los puntos pasan a las cartas y al historial."],
  how_p="¿Ronda mal anotada? Toca <strong>Deshacer</strong> justo después de guardar o bórrala del historial con la <strong>×</strong>; todos los totales se recalculan al instante. <strong>Mostrar a todos</strong> convierte la pantalla en un marcador a pantalla completa para pasarlo por la mesa. Cuando alguien alcanza el objetivo la partida termina sola y anuncia al ganador.",
  faq_h2="Preguntas frecuentes",
  faq=[("¿Cómo se cuentan los puntos en el UNO?",
        "Al terminar la ronda, cada carta que sigue en una mano vale puntos: las numéricas su número, Salta, Cambio de sentido y Roba dos 20 cada una, Comodín y Comodín +4 50 cada una. Con la regla estándar, quien se quedó sin cartas se lleva todos esos puntos; con la regla alternativa, cada uno anota los de su propia mano. La partida llega hasta 500 puntos."),
       ("¿Hasta cuántos puntos se juega al UNO?",
        "La regla oficial termina la partida en 500 puntos. Para partidas más cortas son habituales 200 o 300 — escribe vuestro número en «Jugadores y reglas» y la clasificación y el final de la partida se ajustan."),
       ("¿Cuántos puntos vale un comodín en UNO?",
        "El Comodín y el Comodín +4 valen 50 puntos cada uno. Salta, Cambio de sentido y Roba dos valen 20, y las cartas numéricas su número impreso."),
       ("¿Cuántos puntos valen el Comodín Cambio de manos y los Comodines en blanco?",
        "En la mayoría de las hojas de reglas actuales, el Comodín Cambio de manos y los Comodines en blanco valen 40 puntos cada uno. Algunas ediciones indican 50, así que consulta la hoja que venía en tu caja. El contador de cartas tiene una tecla de 40 puntos para ellos."),
       ("¿En UNO gana la puntuación más alta o la más baja?",
        "Depende de la regla de recuento. Con la regla estándar, quien termina la ronda se lleva los puntos, así que gana quien llega primero a 500: la puntuación más alta. Con la regla alternativa cada uno suma las cartas que le quedan; cuando alguien llega a 500, gana la puntuación más baja."),
       ("¿Se pierden los puntos al cerrar la página?",
        "No. Los puntos se guardan en el navegador: cierras la pestaña y, al volver desde el mismo dispositivo, la partida sigue donde la dejaste."),
       ("¿Puedo corregir una ronda mal anotada?",
        "Sí. Toca Deshacer justo después de guardar, o borra cualquier ronda del historial con la ×; todos los totales se recalculan al momento. También puedes cambiar los nombres a mitad de partida."),
       ("¿Para cuántos jugadores es?",
        "Este marcador está hecho para 4 jugadores — la mesa en la que más se juega al UNO."),
       ("¿Es gratis? ¿Hace falta cuenta?",
        "Es gratis y sin cuenta. Abres la página y a jugar; en el móvil puedes añadirla a la pantalla de inicio y usarla como una app."),
       ("¿Funciona en iPhone y Android?",
        "Sí. Funciona en cualquier navegador del móvil, y desde Safari o Chrome puedes añadirlo a la pantalla de inicio para abrirlo como una app. No hay que instalar nada de ninguna tienda.")],
  features=["Contador de cartas: toca las cartas que quedan y los puntos se suman solos",
            "Reglas de recuento estándar y alternativa",
            "Objetivo ajustable: 500, 300, 200 o el número que quieras",
            "Historial de rondas con deshacer", "Marcador a pantalla completa para enseñarlo en la mesa",
            "En español, inglés, turco y alemán"],
  made_by="Hecho por", foot_link="Código abierto en GitHub", updated="Actualizado:",
  trademark="UNO es una marca registrada de Mattel. Este es un marcador independiente sin relación con Mattel.",
)

ORDER = ["en", "tr", "de", "es"]

# ── the mark: four card colours, a tilted white oval, and a one ───────────
def logo(full_bleed=False, scale=1.0, attrs='aria-hidden="true"'):
    """Rounded for favicons and the page; full-bleed for icons the OS masks itself."""
    if full_bleed:
        quads = ('<path fill="#E0262D" d="M0 0h32v32H0z"/><path fill="#F7B500" d="M32 0h32v32H32z"/>'
                 '<path fill="#1668C9" d="M0 32h32v32H0z"/><path fill="#1A9A52" d="M32 32h32v32H32z"/>')
    else:
        quads = ('<path fill="#E0262D" d="M15 0h17v32H0V15A15 15 0 0 1 15 0z"/>'
                 '<path fill="#F7B500" d="M32 0h17a15 15 0 0 1 15 15v17H32z"/>'
                 '<path fill="#1668C9" d="M0 32h32v32H15A15 15 0 0 1 0 49z"/>'
                 '<path fill="#1A9A52" d="M32 32h32v17a15 15 0 0 1-15 15H32z"/>')
    mark = ('<ellipse cx="33.5" cy="33.5" rx="23.5" ry="15" fill="%s" transform="rotate(-24 33.5 33.5)"/>'
            '<ellipse cx="32" cy="32" rx="23.5" ry="15" fill="#fff" transform="rotate(-24 32 32)"/>'
            '<path fill="%s" d="M27 27.5l7-5.5h3.2l-3.6 20h-6l2.6-14.2-4.2 3.1z"/>') % (INK, INK)
    if scale != 1.0:
        mark = '<g transform="translate(32 32) scale(%s) translate(-32 -32)">%s</g>' % (scale, mark)
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" %s>%s%s</svg>' % (attrs, quads, mark)

# One small card per row of the values table. Decorative: the row text carries
# the meaning, so the glyphs are hidden from assistive tech.
def _svg(body):
    return ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
            'stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % body)
SKIP_SVG = _svg('<circle cx="12" cy="12" r="8"/><path d="M6.5 17.5l11-11"/>')
REVERSE_SVG = _svg('<path d="M5 9h13l-3.5-3.5M19 15H6l3.5 3.5"/>')
SWAP_SVG = _svg('<path d="M7 4v15l-3.5-3.5M17 20V5l3.5 3.5"/>')
GLYPHS = [
  '<span class="cg" style="--g:var(--c4)" aria-hidden="true"><i>7</i></span>',
  '<span class="cg" style="--g:var(--c1)" aria-hidden="true"><i>%s</i></span>' % SKIP_SVG,
  '<span class="cg" style="--g:var(--c3)" aria-hidden="true"><i>%s</i></span>' % REVERSE_SVG,
  '<span class="cg" style="--g:var(--c2)" aria-hidden="true"><i>+2</i></span>',
  '<span class="cg wild" aria-hidden="true"><i></i></span>',
  '<span class="cg wild" aria-hidden="true"><i>+4</i></span>',
  '<span class="cg wild" aria-hidden="true"><i>%s</i></span>' % SWAP_SVG,
]

def url_for(code):
    d = L[code]["dir"]
    return SITE + (d + "/" if d else "")

def plain(s):
    """Markup-free text for structured data and llms.txt."""
    return html.unescape(re.sub(r"<[^>]+>", "", s))

def pretty_date(code):
    y, m, d = LASTMOD.split("-")
    mon = MONTHS[code][int(m) - 1]
    return {"en": "%s %s" % (mon, y), "tr": "%s %s" % (mon, y),
            "de": "%s %s" % (mon, y), "es": "%s de %s" % (mon, y)}[code]

def structured(code):
    c, url = L[code], url_for(code)
    og = SITE + "og-%s.png" % code
    person = SITE + "#author"
    return json.dumps({"@context": "https://schema.org", "@graph": [
      {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "UNO Scoreboard",
       "alternateName": [L[o]["h1"] for o in ORDER if o != "en"], "inLanguage": ORDER,
       "publisher": {"@id": person}},
      {"@type": "Person", "@id": person, "name": AUTHOR, "url": AUTHOR_URL, "sameAs": AUTHOR_SAME},
      {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": c["title"], "description": c["desc"],
       "inLanguage": code, "isPartOf": {"@id": SITE + "#website"},
       "about": {"@type": "Game", "name": "UNO", "sameAs": "https://en.wikipedia.org/wiki/Uno_(card_game)"},
       "primaryImageOfPage": {"@type": "ImageObject", "url": og, "width": 1200, "height": 630},
       "mainEntity": {"@id": url + "#app"}, "author": {"@id": person},
       "datePublished": PUBLISHED, "dateModified": LASTMOD},
      {"@type": "WebApplication", "@id": url + "#app", "name": c["h1"], "alternateName": "UNO Scoreboard",
       "url": url, "applicationCategory": "GameApplication", "applicationSubCategory": "Score keeper",
       "operatingSystem": "Any", "browserRequirements": "Requires JavaScript",
       "inLanguage": code, "description": c["desc"], "image": og, "screenshot": og,
       "featureList": c["features"], "isAccessibleForFree": True,
       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
       "author": {"@id": person}, "dateModified": LASTMOD},
      {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": code,
       "mainEntity": [{"@type": "Question", "name": q,
                       "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]},
      {"@type": "HowTo", "@id": url + "#howto", "name": c["how_h2"], "inLanguage": code,
       "description": c["how_intro"],
       "step": [{"@type": "HowToStep", "position": k + 1, "text": plain(s)}
                for k, s in enumerate(c["how_steps"])]},
    ]}, ensure_ascii=False, indent=2)

def build(code):
    c = L[code]
    base = "../" if c["dir"] else ""
    url = url_for(code)
    e = lambda s: html.escape(s, quote=True)

    alts = "\n".join(
        '<link rel="alternate" hreflang="%s" href="%s">' % (o, url_for(o)) for o in ORDER)
    alts += '\n<link rel="alternate" hreflang="x-default" href="%s">' % SITE
    og_alts = "\n".join('<meta property="og:locale:alternate" content="%s">' % L[o]["locale"]
                        for o in ORDER if o != code)

    # nav links stay relative so the site survives a move to another host or
    # subpath; hreflang above stays absolute, as search engines require.
    def rel(o):
        d = L[o]["dir"]
        return (base + d + "/") if d else (base or "./")

    switcher = "".join(
        '<a href="%s" hreflang="%s" lang="%s" title="%s"%s>%s</a>' % (
            rel(o), o, o, L[o]["native"], ' aria-current="page"' if o == code else "", L[o]["label"])
        for o in ORDER)

    toc = "".join('<a href="#%s">%s</a>' % (i, n)
                  for i, n in zip(["glance", "cards", "rules", "how", "faq"], c["nav"]))
    facts_html = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % f for f in c["facts"])
    rows = "".join('<tr><td>%s%s%s</td><td%s>%s</td></tr>' % (
                       GLYPHS[k], r[0], "<small>%s</small>" % r[2] if r[2] else "",
                       "" if r[1].isdigit() else ' class="word"', r[1])
                   for k, r in enumerate(c["cards_rows"]))
    steps = "".join("<li>%s</li>" % s for s in c["how_steps"])
    faq_html = "\n".join(
        "        <details><summary><h3>%s</h3></summary>\n        <p>%s</p></details>" % (
            html.escape(q, quote=False), html.escape(a, quote=False)) for q, a in c["faq"])

    return """<!doctype html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title_e}</title>
<meta name="description" content="{desc_e}">
<link rel="canonical" href="{url}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<meta name="google-site-verification" content="--69Ku6Po7zBazGgv_LEvgv2dXKL4c4W4TKJ2RplYC0">
<meta name="author" content="{author}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#17141F" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1C1926" media="(prefers-color-scheme: dark)">

<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
{og_alts}
<meta property="og:site_name" content="UNO Scoreboard">
<meta property="og:title" content="{title_e}">
<meta property="og:description" content="{desc_e}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}og-{code}.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{h1}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title_e}">
<meta name="twitter:description" content="{desc_e}">
<meta name="twitter:image" content="{site}og-{code}.png">
<meta name="twitter:image:alt" content="{h1}">
<meta name="twitter:creator" content="{twitter}">

<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{base}favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="{base}icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="{base}apple-touch-icon.png">
<link rel="manifest" href="{base}assets/manifest-{code}.webmanifest">
<meta name="application-name" content="{h1}">
<meta name="apple-mobile-web-app-title" content="{short}">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">

<link rel="preload" href="{base}assets/fonts/rubik-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/rubik-latin-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}assets/app.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#board">{skip}</a>

<main>
  <div class="appzone">
    <div class="band">
      <header class="wrap top">
        <div class="brand">{logo}<h1>{h1}</h1></div>
        <nav class="langs" aria-label="{a_lang}">{switcher}</nav>
      </header>
      <div class="wrap">
        <p class="lead">{lead}</p>
        <noscript><style>#board,#rounds{{display:none}}</style><p class="noscript">{noscript}</p></noscript>
        <section id="board" aria-label="{a_scores}"></section>
      </div>
    </div>
    <section id="rounds" class="wrap rounds" aria-label="{a_history}"></section>
  </div>

  <nav class="wrap toc" aria-label="{a_toc}">{toc}</nav>

  <article class="wrap guide">
    <section id="glance" class="glance">
      <h2>{glance_h2}</h2>
      <p>{glance_p}</p>
      <dl class="facts">{facts_html}</dl>
    </section>

    <section id="cards">
      <h2>{cards_h2}</h2>
      <p>{cards_p1}</p>
      <div class="values-wrap"><table class="values">
        <thead><tr><th scope="col">{col_card}</th><th scope="col">{col_points}</th></tr></thead>
        <tbody>{rows}</tbody>
      </table></div>
      <p>{cards_p2}</p>
    </section>

    <section id="rules">
      <h2>{rules_h2}</h2>
      <p>{rules_intro}</p>
      <div class="rules">
        <div class="rule" style="--tagbg:var(--c1);--tagfg:#fff">
          <span class="tag">{rule1_tag}</span>
          <h3>{rule1_h3}</h3>
          <p>{rule1_p}</p>
          <p class="example">{rule1_ex}</p>
        </div>
        <div class="rule" style="--tagbg:var(--c4);--tagfg:#fff">
          <span class="tag">{rule2_tag}</span>
          <h3>{rule2_h3}</h3>
          <p>{rule2_p}</p>
          <p class="example">{rule2_ex}</p>
        </div>
      </div>
    </section>

    <section id="how">
      <h2>{how_h2}</h2>
      <p>{how_intro}</p>
      <ol class="steps">{steps}</ol>
      <p>{how_p}</p>
    </section>

    <section id="faq">
      <h2>{faq_h2}</h2>
      <div class="faq">
{faq_html}
      </div>
    </section>
  </article>
</main>

<footer class="sitefoot"><div class="wrap">
  <div class="foot-brand">{logo}<span>{h1}</span></div>
  <div class="foot-links">
    <span>{made_by} <a href="{author_url}" rel="author">{author}</a></span>
    <a href="{repo}">{foot_link}</a>
    <span>{updated} <time datetime="{lastmod}">{date}</time></span>
  </div>
  <small>{trademark}</small>
</div></footer>

<script src="{base}assets/app.js" defer></script>
</body>
</html>
""".format(code=code, base=base, url=url, site=SITE, alts=alts, og_alts=og_alts, switcher=switcher,
           toc=toc, facts_html=facts_html, rows=rows, steps=steps, faq_html=faq_html, ld=structured(code),
           logo=logo(), title_e=e(c["title"]), desc_e=e(c["desc"]), date=pretty_date(code), lastmod=LASTMOD,
           author=AUTHOR, author_url=AUTHOR_URL, twitter=TWITTER, repo=REPO, **c)

def manifest(code):
    c = L[code]
    return json.dumps({
      "id": url_for(code), "name": c["h1"], "short_name": c["short"], "description": c["desc"],
      "lang": code, "dir": "ltr", "start_url": url_for(code), "scope": SITE,
      "display": "standalone", "orientation": "any",
      "background_color": INK, "theme_color": INK,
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
        out.append("  </url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"

def llms():
    """A plain-text brief for AI assistants and answer engines (llmstxt.org)."""
    c = L["en"]
    out = ["# UNO Scoreboard", "",
           "> Free web scoreboard and points calculator for four-player UNO. Players tap the cards left in each "
           "hand and the page adds the points, keeps the round history and shows who is closest to the goal. "
           "No account, no install, no ads; scores stay in the browser. Available in English, Turkish, German "
           "and Spanish.", "",
           "## Pages", ""]
    for o in ORDER:
        out.append("- [%s](%s): %s" % (L[o]["h1"] + " (" + L[o]["native"] + ")", url_for(o), L[o]["desc"]))
    out += ["", "## UNO scoring, in short", "", plain(c["glance_p"]), ""]
    out += ["| %s | %s |" % (c["col_card"], c["col_points"]), "|---|---|"]
    out += ["| %s | %s%s |" % (r[0], r[1], " (%s)" % r[2].lower() if r[2] else "") for r in c["cards_rows"]]
    out += ["", "- **%s (%s):** %s" % (c["rule1_h3"], c["rule1_tag"].lower(), plain(c["rule1_p"])),
            "- **%s (%s):** %s" % (c["rule2_h3"], c["rule2_tag"].lower(), plain(c["rule2_p"])), "",
            "## %s" % c["how_h2"], ""]
    out += ["%d. %s" % (k + 1, plain(s)) for k, s in enumerate(c["how_steps"])]
    out += ["", "## %s" % c["faq_h2"], ""]
    for q, a in c["faq"]:
        out += ["### " + q, "", a, ""]
    out += ["## About", "",
            "- Author: %s (%s)" % (AUTHOR, AUTHOR_URL),
            "- Source code: %s (MIT licence)" % REPO,
            "- Last updated: %s" % LASTMOD,
            "- %s" % c["trademark"], ""]
    return "\n".join(out)

def w(path, text):
    d = os.path.dirname(path)
    if d and not os.path.isdir(d): os.makedirs(d)
    io.open(path, "w", encoding="utf-8", newline="\n").write(text)
    print("  %-42s %6d bytes" % (path, len(text.encode("utf-8"))))

if __name__ == "__main__":
    if "--og-json" in sys.argv:
        print(json.dumps({o: dict(h1=L[o]["h1"], tagline=L[o]["og_tagline"]) for o in ORDER}, ensure_ascii=False))
        sys.exit(0)
    print("building %d languages" % len(ORDER))
    for code in ORDER:
        d = L[code]["dir"]
        w(os.path.join(d, "index.html") if d else "index.html", build(code))
        w("assets/manifest-%s.webmanifest" % code, manifest(code))
    w("favicon.svg", logo(attrs='role="img" aria-label="UNO Scoreboard"') + "\n")
    w("assets/icon-maskable.svg", logo(full_bleed=True, scale=0.78, attrs="") + "\n")
    w("assets/icon-touch.svg", logo(full_bleed=True, scale=0.92, attrs="") + "\n")
    w("sitemap.xml", sitemap())
    w("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % SITE)
    w("llms.txt", llms())
    print("done")
