# UNO Scoreboard

A scoreboard for four-player UNO. Tap the cards left in a hand and let it do the adding.

**[English](https://mucahitgurbuz.github.io/uno-puan-masasi/)** ·
[Türkçe](https://mucahitgurbuz.github.io/uno-puan-masasi/tr/) ·
[Deutsch](https://mucahitgurbuz.github.io/uno-puan-masasi/de/) ·
[Español](https://mucahitgurbuz.github.io/uno-puan-masasi/es/)

![UNO Scoreboard](og-en.png)

## What it does

What actually slows a table down is adding up the cards left in someone's hand, so that is the
centrepiece. Tap **Score round**, tap who went out, then tap each card the others are still
holding — 0–9 at face value, 20 for Skip / Reverse / Draw Two, 50 for Wild / Wild Draw Four, 40 for
the Swap Hands and blank Wilds in newer decks — and the total builds itself. Already added it up?
Type the number instead.

Beyond that:

- **Two scoring rules**, both from Mattel's rule sheet: *winner collects* (standard) and
  *everyone counts their own* (alternative, lowest score wins). Standings, progress bars and the
  end of the game all follow the choice.
- **Adjustable goal.** 500 by default; 200, 300, or any number you play to.
- **Live standings** on four score cards: rank, points to go, and what the last round added.
- **Show everyone** — a full-screen, ranked scoreboard to pass around the table. It keeps the
  screen awake and lays out two-up in landscape.
- **Undo everywhere.** Saving or deleting a round offers Undo; a half-entered round survives
  closing the sheet.
- **Editable player names**, mid-game included.
- Scores live in the browser and are **shared across languages**, so switching language never
  costs a game in progress.

Light and dark themes are designed separately, it is built mobile-first with the two main actions
in thumb reach, it works with a keyboard and a screen reader, and it can be added to a phone's
home screen. No dependencies, no tracking, no external requests — the font is self-hosted.

## Scoring rules

| Rule | Who scores | At the limit |
|---|---|---|
| Winner collects (standard) | The player who goes out takes everyone else's remaining cards | First to reach it **wins** |
| Everyone counts their own (alternative) | Each player adds their own remaining cards; whoever went out scores 0 | When someone reaches it, the **lowest score wins** |

## Layout

```
index.html                  English (canonical /)
tr/  de/  es/               one directory per language
assets/app.css              styles, shared by every page
assets/app.js               the app, with all UI strings for every language
assets/fonts/               Rubik (variable, latin + latin-ext), self-hosted under the OFL
assets/manifest-*.json      one web app manifest per language
build.py                    generates every index.html, the manifests, favicon.svg, the sitemap and llms.txt
tools/render-images.js      renders the PNG icons and the share images (og-*.png)
sitemap.xml · robots.txt    with a full hreflang cluster
llms.txt                    a plain-text brief of the page for AI assistants
```

## Search and answer engines

Each page carries a canonical URL, a full hreflang cluster, Open Graph and Twitter cards, and one
JSON-LD graph: `WebSite`, `WebPage`, `WebApplication`, `FAQPage` and `HowTo`. The rules, card
values and FAQ are plain HTML in the page, so crawlers and assistants read them without running
JavaScript.

Two things only work at the root of a host, which a GitHub Pages *project* site does not have:
`robots.txt` (crawlers only look for `/robots.txt`) and the favicon Google shows in search results
(one per hostname). Pointing a custom domain at the site makes both effective; until then, submit
`sitemap.xml` in Search Console directly.

## Adding a language

1. Add an entry to `L` in [`build.py`](build.py) — the page copy, the FAQ and the metadata.
2. Add a matching block to `STRINGS` in [`assets/app.js`](assets/app.js) — the UI strings.
3. Run `python3 build.py`.

The hreflang cluster, sitemap, language switcher, manifests, structured data and `llms.txt` all
follow from those two entries. CI fails the build if the committed pages do not match `build.py`'s
output.

The share image for the new language comes from `node tools/render-images.js` (needs Playwright
with Chromium). Run it again whenever the mark in `build.py` or the headline copy changes.

## Running it locally

No build step for the site itself and no dependencies:

```sh
git clone https://github.com/mucahitgurbuz/uno-puan-masasi.git
cd uno-puan-masasi
python3 -m http.server 8000
```

## Deployment

Every push to `main` publishes to GitHub Pages via
[`pages.yml`](.github/workflows/pages.yml). The workflow enables Pages itself if needed
(`actions/configure-pages` with `enablement: true`) — nothing to switch on in the repo settings.

## License

MIT — see [LICENSE](LICENSE).

UNO is a registered trademark of Mattel. This is an independent scoreboard with no affiliation to Mattel.
