# UNO Scoreboard

A scoreboard for four-player UNO. Tap the cards left in a hand and let it do the adding.

**[English](https://mucahitgurbuz.github.io/uno-puan-masasi/)** ·
[Türkçe](https://mucahitgurbuz.github.io/uno-puan-masasi/tr/) ·
[Deutsch](https://mucahitgurbuz.github.io/uno-puan-masasi/de/) ·
[Español](https://mucahitgurbuz.github.io/uno-puan-masasi/es/)

![UNO Scoreboard](og-en.png)

## What it does

What actually slows a table down is adding up the cards left in someone's hand, so that is the
centrepiece: hit **“Count cards”** and tap each remaining card — 0–9 at face value, 20 for
Skip / Reverse / Draw Two, 50 for Wild / Wild Draw Four — and the total builds itself.

Beyond that:

- **Two scoring rules.** *Winner collects* (the official rule) and *everyone counts their own*
  (the house rule). Standings, the progress bar and the end-of-game screen all follow the choice.
- **Adjustable limit.** 500 by default; 200, 300, whatever you play to.
- **Live standings** and how far each player is from the limit.
- **Deletable round history** — a mistyped round goes away with ×, totals recalculate on the spot.
- **Editable player names**, mid-game included.
- Scores live in the browser and are **shared across languages**, so switching language never
  costs a game in progress.

Light and dark themes are designed separately, it is built mobile-first, and it can be added to a
phone's home screen.

## Scoring rules

| Rule | Who scores | At the limit |
|---|---|---|
| Winner collects | The player who goes out takes everyone else's remaining cards | First to reach it **wins** |
| Everyone counts their own | Each player adds their own remaining cards; whoever went out scores 0 | First past it is **out**, lowest score wins |

## Layout

```
index.html                  English (canonical /)
tr/  de/  es/               one directory per language
assets/app.css              styles, shared by every page
assets/app.js               the app, with all UI strings for every language
assets/manifest-*.json      one web app manifest per language
build.py                    generates every index.html, the manifests and the sitemap
og-*.png                    share images, one per language
sitemap.xml · robots.txt    with a full hreflang cluster
```

## Adding a language

1. Add an entry to `L` in [`build.py`](build.py) — the page copy, the FAQ and the metadata.
2. Add a matching block to `STRINGS` in [`assets/app.js`](assets/app.js) — the UI strings.
3. Run `python3 build.py`.

The hreflang cluster, sitemap, language switcher and manifests all follow from those two entries.
CI fails the build if the committed pages do not match `build.py`'s output.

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
