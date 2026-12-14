# kwilleng-openwebui-toolbox

A curated meta-repository of [Open WebUI](https://openwebui.com) extensions by
**Juergen Kratochwill** — the skills that steer a model through structured
workflows, and the tools that give it real capabilities.

Every extension lives here as a **Git submodule pinned to an exact commit**, so
the whole toolbox is reproducible: the same checkout always builds the same
set of extensions.

![kwilleng-openwebui-toolbox showcase](docs/assets/img/showcase-full.png)

*Full showcase sheet — [hero](docs/assets/img/hero.png) ·
[skills](docs/assets/img/skills.png) · [tools](docs/assets/img/tools.png)*

---

## Layout

```
kwilleng-openwebui-toolbox/
├── skills/                          prompt-driven SKILL.md packages
│   ├── ldr-openwebui-skill/
│   ├── solidcraft-openwebui-skill/
│   ├── germany-jobsearch-openwebui-toolbox/
│   └── kleinanzeigen-search/
├── tools/                           function-calling Python modules
│   ├── transitous-openwebui-tool/
│   └── MDToGotenbergPDF/
└── docs/assets/                     showcase cards (HTML source + PNG renders)
```

The split follows how Open WebUI consumes each one:

| | **Skills** | **Tools** |
|---|---|---|
| Contract | `SKILL.md` instructions the model reads | `Tools` class + `Valves` settings |
| Execution | Model drives bundled Python helpers over several steps | Single function call, results returned directly |
| Registration | Skill folder in Open WebUI | Tool module in Open WebUI |

---

## Skills

Prompt-driven packages. The model reads `SKILL.md` and follows it, calling the
bundled Python helpers to complete a multi-step job.

### [Local Deep Research](skills/ldr-openwebui-skill)

![Local Deep Research skill card](docs/assets/img/skills.png)

Wraps a running **Local Deep Research** server: launch research runs, stream
progress, validate reports, and persist sessions across conversations.

* `skills/ldr-openwebui-skill` — 10 files, 3 Python modules
* Skill contract: `skill/SKILL.md`; tests in `tests/test_ldr_tools.py`
* Exposes `tools/ldr_client.py` and `tools/ldr_tools.py`
* Upstream: <https://github.com/rejuce/ldr-openwebui-skill> (branch `master`)

### [SolidCraft MCP](skills/solidcraft-openwebui-skill)

Drives the **SolidCraft** CAD/CAM desktop app over its MCP stdio server: build
parametric models, then render isometric, top and front views.

* `skills/solidcraft-openwebui-skill` — 10 files, 2 Python modules
* Skill contract: `skill/SKILL.md`
* Exposes `tools/mcp_driver.py` and `tools/render_views.py`
* Upstream: <https://github.com/rejuce/solidcraft-openwebui-skill> (branch `master`)

### [Germany Job Search](skills/germany-jobsearch-openwebui-toolbox)

One unified CLI over **three German job boards** — Arbeitsagentur, Arbeitnow and
Indeed — with search, detail fetch, and three-sentence abstracts per posting.

* `skills/germany-jobsearch-openwebui-toolbox` — 10 files, 5 Python modules
* Skill contract: `SKILL.md`; CLI `cli.py`; sources under `sources/`
* Upstream: <https://github.com/rejuce/germany-jobsearch-openwebui-toolbox> (branch `main`)

### [Kleinanzeigen Search](skills/kleinanzeigen-search)

Polite scraper + generic analysis toolkit for **kleinanzeigen.de** (German
classifieds, formerly eBay-Kleinanzeigen): crawl any query, get price stats,
top-N cheapest listings, charts and seller account age. Product-agnostic —
domain-specific filtering (e.g. GPUs) lives in the prompt layer.

* `skills/kleinanzeigen-search` — 11 files, 7 Python modules
* Skill contract: `SKILL.md`; CLI `python3 -m kleinanzeigen` (search/analyze);
  example domain extension `scripts/gpu_analysis.py`
* Upstream: <https://github.com/rejuce/kleinanzeigen-search> (branch `master`)

---

## Tools

Function-calling Python modules with a `Tools` class and `Valves` settings —
registered in Open WebUI and called directly by the model.

### [Transitous Routing](tools/transitous-openwebui-tool)

![Transitous Routing tool card](docs/assets/img/tools.png)

Plans public transport journeys from real timetables via
[Transitous](https://transitous.org) / [MOTIS](https://github.com/Motion-Project/motis):
geocode places, resolve stops, then plan trips with transfers and alternatives.

* `tools/transitous-openwebui-tool` — 3 files, 1 Python module
* Tools: `plan_trip`, `geocode_place`
* Upstream: <https://github.com/rejuce/transitous-openwebui-tool> (branch `main`)

### [Markdown → PDF](tools/MDToGotenbergPDF)

Converts markdown into GitHub-style PDFs through a self-hosted
[Gotenberg](https://github.com/gotenberg/gotenberg) service, with native Mermaid
diagrams and real file-storage download links.

* `tools/MDToGotenbergPDF` — 3 files, 1 Python module
* Upstream: <https://github.com/rejuce/MDToGotenbergPDF> (branch `main`)

---

## Getting started

```bash
git clone --recurse-submodules https://github.com/rejuce/kwilleng-openwebui-toolbox.git
cd kwilleng-openwebui-toolbox
```

Already cloned without `--recurse-submodules`? Pull the pinned commits with:

```bash
git submodule update --init --recursive
```

Each subdirectory is independently versioned. To move an extension to a newer
commit, update it in place and record the new pin:

```bash
git -C skills/ldr-openwebui-skill pull --ff-only
git add skills/ldr-openwebui-skill
git commit -m "chore: bump ldr-openwebui-skill"
```

To update every submodule to the tip of its tracked branch:

```bash
git submodule update --remote --merge
```

---

## Regenerating the showcase cards

The cards are generated from HTML with headless Chromium, so they stay
version-controlled and reviewable as source:

```bash
python3 docs/assets/render_cards.py
```

This rewrites `docs/assets/img/*.png` from `docs/assets/cards.html`.

| File | Contents |
|---|---|
| `docs/assets/img/hero.png` | Title banner with the toolbox statistics |
| `docs/assets/img/skills.png` | The three skill cards |
| `docs/assets/img/tools.png` | The two tool cards |
| `docs/assets/img/foot.png` | Footer strip |
| `docs/assets/img/showcase-full.png` | All blocks combined |

The palette is taken from the project site
(<https://portfolio.kwilleng.de/css/styles.css>): accent green `#2ecc71`,
deep navy `#2c3e50` / `#1a2530`, and cyan `#0dcaf0`.

> The renderer needs Chromium (`chromium`, `chromium-browser`, or
> `google-chrome`) on `PATH` and Pillow for the crop step.

---

## Extensions at a glance

| Extension | Kind | Path | Pinned commit |
|---|---|---|---|
| Local Deep Research | Skill | `skills/ldr-openwebui-skill` | `26a01bc` |
| SolidCraft MCP | Skill | `skills/solidcraft-openwebui-skill` | `5de8b45` |
| Germany Job Search | Skill | `skills/germany-jobsearch-openwebui-toolbox` | `4d4edbc` |
| Kleinanzeigen Search | Skill | `skills/kleinanzeigen-search` | `c88aa2c` |
| Transitous Routing | Tool | `tools/transitous-openwebui-tool` | `cdf610b` |
| Markdown → PDF | Tool | `tools/MDToGotenbergPDF` | `537750e` |

---

## Related

* [portfolio](https://github.com/rejuce/portfolio) — the personal site this
  palette comes from

---

<p align="center"><sub>Copyright © Juergen Kratochwill ·
<a href="https://portfolio.kwilleng.de">portfolio.kwilleng.de</a> ·
<a href="https://github.com/rejuce">github.com/rejuce</a></sub></p>
