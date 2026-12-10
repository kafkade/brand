# brand

The kafkade app system: the rules, colours, fonts, and history shared by every kafkade
app.

<!-- markdownlint-disable-next-line MD033 -->
<p><img src="assets/apps/brega-icon-light.svg" width="72" alt="brega"> <img src="assets/apps/toku-icon-light.svg" width="72" alt="toku"> <img src="assets/apps/fond-icon-light.svg" width="72" alt="fond"> <img src="assets/apps/ldgr-icon-light.svg" width="72" alt="ldgr"> <img src="assets/apps/rook-icon-light.svg" width="72" alt="rook"> <img src="assets/apps/kento-icon-light.svg" width="72" alt="kento"> <img src="assets/apps/cork-icon-light.svg" width="72" alt="cork"> <img src="assets/apps/kora-icon-light.svg" width="72" alt="kora"></p>

| App | What it is | Brand |
| --- | --- | --- |
| **brega** | Tasks, habits, and capacity | [guidelines](https://github.com/kafkade/brega/blob/main/brand/brand-guidelines.md) |
| **toku** | A private personal library | [guidelines](https://github.com/kafkade/toku/blob/main/brand/brand-guidelines.md) |
| **fond** | Recipes and cooking | [guidelines](https://github.com/kafkade/fond/blob/main/brand/brand-guidelines.md) |
| **ldgr** | Zero-knowledge personal finance | [guidelines](https://github.com/kafkade/ldgr/blob/main/brand/brand-guidelines.md) |
| **rook** | A training journal | [guidelines](https://github.com/kafkade/rook/blob/main/brand/brand-guidelines.md) |
| **kento** | A private reading system: feeds, saved pages, highlights | [guidelines](https://github.com/kafkade/kento/blob/main/brand/brand-guidelines.md) |
| **cork** | A calm distraction blocker and focus timer | [guidelines](https://github.com/kafkade/cork/blob/main/brand/brand-guidelines.md) |
| **kora** | A listener-owned podcast app for iPhone and Mac, in development | [guidelines](https://github.com/kafkade/kora/blob/main/brand/brand-guidelines.md) |

## What's here

| Path | Contents |
| --- | --- |
| [docs/app-system.md](docs/app-system.md) | The family rules: names, the ember dot, geometry, weight, type |
| [docs/colour-registry.md](docs/colour-registry.md) | One colour per app, with measured contrast, and candidates for the next app |
| [docs/playbook.md](docs/playbook.md) | How to brand a new kafkade app, with the lessons learned so far |
| [explorations/](explorations/) | Every concept round for each app, with what was kept and why |
| [fonts/](fonts/) | Canonical Space Grotesk and IBM Plex files with their OFL licences |
| [tools/contrast.py](tools/contrast.py) | Contrast checks for the registry and for proposed colours (no dependencies) |
| [tools/check.py](tools/check.py) | CI checks for links, SVGs, file sizes, and font licences |
| `assets/apps/` | Each app's current icon (copied from its repo, for this page) |

Each app keeps its own `brand/` folder (mark, generator, assets) in its repository. The
websites live in [kafkade/app-sites](https://github.com/kafkade/app-sites). This
repository's settings are managed in kafkade/github-infra (`repos/brand/`). The system
grew out of the kafkade identity in kafkade.com's
[brand guidelines](https://github.com/kafkade/kafkade.com/blob/main/brand/brand-guidelines.md).

## Licensing

The kafkade and app names, marks, and wordmarks identify kafkade's projects; they are not
licensed for other products or for uses that suggest endorsement. The fonts in `fonts/`
are distributed under the SIL Open Font License 1.1 (`fonts/OFL-*.txt`).
