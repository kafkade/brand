# AGENTS.md — guidance for coding agents working on brand

This repository holds the kafkade app system: the family rules, colour registry, fonts,
and concept history shared by every kafkade app (brega, toku, fond, ldgr, rook, kento, cork, kora, and the
next one). It is documentation and assets, not an app. This file covers what an agent needs
that isn't obvious from the files themselves.

## Layout

| Path | Role |
| --- | --- |
| `docs/app-system.md` | The family rules: names, the ember dot, geometry, weight and colour, type, what every app ships, what isn't allowed |
| `docs/colour-registry.md` | One tile colour per app, with measured contrast, plus candidates for the next app |
| `docs/playbook.md` | How to brand a new app, step by step, with pitfalls seen so far |
| `explorations/<app>/` | Archive of every concept round, numbered in order, each with a `README.md` saying what was kept and why |
| `fonts/` | Canonical Space Grotesk and IBM Plex `.woff2` files, `fonts.css`, and their OFL licences |
| `kafkade_brand/` | Shared generator for every app's tile, wordmark, lockups, app icons, banner, and preview; apps install it pinned to a commit (`pyproject.toml`) |
| `tests/` | Golden test for `kafkade_brand`: builds a fixture app and compares every output's hash with `tests/golden.txt` |
| `tools/contrast.py` | WCAG contrast checks for the registry and proposed colours; `--check` fails if the registry doc has drifted |
| `tools/check.py` | CI checks: relative links, SVGs parse, file size cap, font licences |
| `.github/workflows/ci.yml` | Runs markdownlint, both tools, and the generator's golden test; the aggregate `CI` job is the required check |
| `assets/apps/` | Each app's current light icon, **copied** from its repo for the README |

## Where things live

This repo owns the **family** rules. Each app's own mark lives in its repository:

- **App repos** (`kafkade/brega`, `toku`, `fond`, `ldgr`, `rook`, `kento`, `cork`, …) each keep a `brand/` folder
  with `brand-guidelines.md`, a `build.py`, `preview.html`, and `assets/`. Each
  `build.py` defines only that app's mark, colours, and copy, and calls `kafkade_brand`
  from this repo, pinned by commit in the app's `brand/requirements.txt`. The SVGs,
  preview, and `brand/fonts/` are generated: change an app's mark in its `build.py`
  there, never by editing outputs, and never by drawing it here.
- **Changing `kafkade_brand`** changes every app's outputs once its pin moves. Keep the
  golden test passing; when an output change is intended, regenerate `tests/golden.txt`
  (`python3 tests/test_generator.py --update`) and say so in the PR. Then move each
  app's pin in its own PR and review the diff of its generated files.
- **kafkade/kafkade.com** `brand/brand-guidelines.md` is the parent identity this
  system grew out of (Flexoki, Space Grotesk, IBM Plex, ember red); it links back here
  and keeps a copy of the assigned tile colours. The site's own design (`DESIGN.md`) has
  since diverged; that doesn't change the apps. For apps under **Now building** on the
  site, `public/apps/<app>.svg` is a copy of the app's light icon.
- **kafkade/app-sites** holds the app websites.
- **kafkade/github-infra** (`repos/brand/`) manages this repo's settings and labels.

When an app's icon changes, refresh its copy in `assets/apps/` so the README matches.

## Invariants

1. **App names are all lowercase everywhere** — wordmarks, display names, headings,
   tables, and prose, including at the start of a sentence — unless an app's
   guidelines say otherwise. The endorsement line is **by kafkade**.
2. **One colour per app.** `docs/colour-registry.md` and `REGISTRY` and `CANDIDATES`
   in `tools/contrast.py` must stay in sync. When assigning a colour, add it to
   `REGISTRY`, remove it from `CANDIDATES` if listed, add the app to the Assigned table,
   rerun the tool, and paste both generated tables into the registry. Never reuse another app's tile colour.
   Any change to an assigned colour also updates the copy in kafkade.com's brand
   guidelines (or flags it there).
3. **Measured, not estimated.** Contrast figures in `docs/colour-registry.md` come
   from `python3 tools/contrast.py`, and `python3 tools/contrast.py --check` (run in CI)
   fails if its Assigned table, measured table, or candidates table disagree with
   `REGISTRY` and `CANDIDATES`. The thresholds in `docs/app-system.md` (about 6 : 1, under about
   2.5 : 1) are policy, not measurements; change them deliberately.
4. **The ember dot rules are fixed**: ember `#AF3029` on light grounds, bright ember
   `#D14D41` on dark ones; where the dot is under about 2.5 : 1 on the tile it sits on
   paper or in a cut-out ring. Don't recolour it.
5. **Explorations are history.** Add new rounds as the next numbered folder
   (`NN-short-name/`) and update that app's `explorations/<app>/README.md` and
   `explorations/README.md`. Don't rewrite or delete earlier rounds. Keep SVGs exact;
   keep raster previews downscaled (the originals were about 95 MB).
6. **Fonts are canonical copies under the OFL.** Don't add fonts without their licence
   file, and don't modify the font files. The brand faces are for wordmarks and
   marketing; apps use system fonts for interface text.
7. **Keep the docs consistent with each other.** A rule changed in `app-system.md`
   often also appears in `playbook.md`, `colour-registry.md`, the README tables, or the
   app repos' guidelines; update or flag every copy.

## Adding a new app

Follow `docs/playbook.md`. In this repo that means: assign a colour (invariant 2), add
the app to the tables in `README.md` and `docs/app-system.md` (including what its dot
does), add `assets/apps/<app>-icon-light.svg`, and add an `explorations/<app>/`
archive. Changes the app needs elsewhere (its repo, app-sites, github-infra labels such
as `app/<name>`) are listed in the playbook's roll-out step; flag them rather than
assuming they're done.

## Conventions

- **Spelling and voice:** British spelling as in the existing docs (*colour*,
  *licence* as a noun). Short, plain sentences; tables for comparisons; no marketing
  language.
- **Colours:** uppercase hex with the Flexoki name where one exists
  (`deep teal #1C6C66`). Contrast is written `6.0 : 1`.
- **Markdown** is linted with markdownlint-cli2 (`.markdownlint-cli2.jsonc`). Wrap
  prose at about 88 columns to match the existing files. Inline HTML needs a
  `markdownlint-disable-next-line MD033` comment, as in `README.md`.
- **Links:** relative links within this repo; full GitHub URLs to other kafkade repos.
- **Python:** standard library only, runnable with plain `python3`, except
  `kafkade_brand/`, which needs fontTools (pinned in `pyproject.toml`).

## Validate

The same commands CI runs:

```sh
npx markdownlint-cli2@0.24.2 "**/*.md"
python3 tools/check.py                    # links, SVGs, file sizes, font licences
python3 tools/contrast.py --check         # docs/colour-registry.md matches REGISTRY
pip install . && python3 -m unittest discover tests   # kafkade_brand golden outputs
```

Also useful:

```sh
python3 tools/contrast.py                 # print the measured and candidate tables
python3 tools/contrast.py "#RRGGBB"       # check a proposed tile colour
```

`tools/check.py` caps files at 256 KiB, which only catches full-size originals; keep
exploration previews downscaled anyway. It doesn't check external URLs or that
`assets/apps/` matches the app repos.

## CI and branch protection

Jobs live in `.github/workflows/ci.yml`. The aggregate `CI` job is the only required
check, set in `repos/brand/main.tf` in kafkade/github-infra, so other jobs can change
freely as long as they stay in its `needs`. Renaming the `CI` job, or requiring another
check, needs a matching github-infra change, or every PR stays blocked waiting for a
check that never reports. Flag this whenever you touch CI.

## Git policy

- **Never modify git history**: no `commit`, `push`, `rebase`, `merge`,
  `cherry-pick`, `revert`, `reset`, `tag`, `am`, or `stash drop`, and no branch
  creation or deletion. Applies to all agents and sub-agents, including CI or
  cleanup work.
- Read-only git is fine (`status`, `diff`, `log`, `show`, …), as are `git add`,
  `git mv`, and `git stash push`.
- Never create, merge, or close pull requests (via `gh`, MCP tools, or anything
  else); PR management is the maintainer's job.
- Present changes and let the maintainer commit.

## Pull requests

- PR titles use conventional commits: `docs: …`, `feat: …`, `fix: …`, `chore: …`.
  Most changes here are `docs:`; scope by app or area when it helps
  (`docs(registry): …`, `feat(toku): …`).
- Labels in this repo: `area/system`, `area/registry`, `area/tooling`, and
  `app/<name>`.
- There is no `CHANGELOG.md`; the concept archive and git history record changes.
