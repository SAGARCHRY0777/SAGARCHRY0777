# Profile repo: structure and maintenance

This repository is the GitHub **profile README** for `SAGARCHRY0777`.
Everything visible on <https://github.com/SAGARCHRY0777> comes from here.

**Goal:** a hiring manager understands in one screen what Sagar builds, sees one measured
result per project, and can click through to code that backs it.

```
SAGARCHRY0777/
├── README.md                     the profile page
├── assets/
│   ├── banner.py                 draws the two banners below
│   ├── banner-light.svg          header for GitHub's light theme
│   └── banner-dark.svg           header for GitHub's dark theme
├── .github/
│   ├── dependabot.yml            keeps the workflow actions up to date
│   ├── scripts/
│   │   └── generate-stats.mjs    draws the stat cards (no npm dependencies)
│   └── workflows/
│       ├── snake.yml             contribution snake  → branch `output`
│       └── stats.yml             stat cards          → branch `metrics`
└── docs/
    └── STRUCTURE.md              this file
```

Generated files live on **separate branches**, so `main` never gets bot commits:

| Branch    | Written by   | Files                                        |
|-----------|--------------|----------------------------------------------|
| `output`  | `snake.yml`  | `snake.svg`, `snake-dark.svg`, `snake.gif`   |
| `metrics` | `stats.yml`  | `stats.svg`, `calendar.svg`, `languages.svg`, `rhythm.svg` |

The README shows `stats.svg`, `calendar.svg` and the snake, folded under "GitHub activity".

---

## Setup

Both workflows run on a schedule and on push, and need no secrets: `generate-stats.mjs`
uses the built-in `GITHUB_TOKEN`. Each workflow asks for `contents: write` itself, so the
repository's default workflow permission (read) does not need changing. Until a workflow's
first green run, its image shows as broken on the profile.

Preview the cards without a token:

```bash
node .github/scripts/generate-stats.mjs --mock   # writes dist/*.svg (git-ignored)
```

---

## Editing guide

| Want to change | Edit |
|---|---|
| Name, role line or legend in the banner | `NAME`, `ROLE`, `LEGEND` in `assets/banner.py`, then run it (below) |
| Intro paragraph | `README.md`, the bold line under the banner |
| Projects | `README.md` → **Projects**: link, one sentence with the measured result, a picture from that repo (light and dark), tools |
| Skills | `README.md` → **Tools I use** |
| Contact links | `README.md`, the line above **Projects** |
| Stat-card colours or numbers | `.github/scripts/generate-stats.mjs`: palette in `C` and `HEAT`, one function per card |
| How often stats refresh | `.github/workflows/stats.yml`, the `cron` line |
| Snake colours | `.github/workflows/snake.yml`, `color_snake` and `color_dots` |

Redraw the banners (IBM Plex Sans is embedded as a subset, under the SIL Open Font License):

```powershell
pip install fonttools
npm pack @fontsource/ibm-plex-sans; tar -xzf (Get-Item fontsource-ibm-plex-sans-*.tgz)
python assets/banner.py package/files
```

### Palette

Calm blues for everything normal and one amber for the thing worth noticing, the way
industrial control screens keep colour for alarms. Every colour pair was checked for
colour-blind separation and contrast against its background.

| Role | Light | Dark |
|---|---|---|
| Background | `#f4f7fb` | `#0f2136` |
| Text | `#14263b` | `#e6edf5` |
| Secondary text | `#566579` | `#9aabbf` |
| Signal blue | `#2563c9` | `#5b97f0` |
| Normal range, teal | `#0f8f7e` | `#2fb39c` |
| Alarm, amber | `#b8740a` | `#d38c24` |

Project charts come from their own repos and already follow GitHub's light and dark page
colours (`*-dark.png`).

### Previewing the README

GitHub's sanitizer strips `<style>`, so only HTML attributes (`width`) and `<picture>`
light/dark switching are relied on. The truest preview is GitHub's own renderer:

```powershell
gh api -X POST markdown -F text=@README.md -f mode=gfm -f context=SAGARCHRY0777/SAGARCHRY0777 > preview.html
```

### Why the stat cards are drawn here, not by a public service

Measured 2026-08-26. GitHub proxies every README image through **camo**, which gives up
after a few seconds, so a slow service renders as a broken image even when it returns 200:

| Service | Result | Verdict |
|---|---|---|
| `github-readme-stats.vercel.app` | `503` | rate-limited |
| `github-readme-activity-graph.vercel.app` | `402` | hosting paused |
| `github-profile-trophy.vercel.app` | `402` | hosting paused |
| `github-readme-streak-stats.herokuapp.com` | dead | Heroku free tier gone |
| `streak-stats.demolab.com` | 200 but **17–25 s** | too slow for camo |
| `lowlighter/metrics` action | fails on `GITHUB_TOKEN` | needs a personal token |

`generate-stats.mjs` writes every card to the `metrics` branch, served from
`raw.githubusercontent.com`: no rate limits and no third party to go 402 or 503. A failed
API call fails the run, so a card with undercounted totals is never published.

If you re-add an external card, time it first:

```bash
curl -s -o /dev/null -w "%{http_code} in %{time_total}s\n" "<url>"
```

---

## Daily workflow

```bash
git pull            # bots only write to `output` / `metrics`, so main stays conflict-free
# edit README.md / assets
git add -A
git commit -m "Describe the change"
git push
```
