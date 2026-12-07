# kafkade_brand

Shared generator for kafkade app brand assets. Each app's `brand/build.py` defines its
mark, colours, and copy as an `App`, then calls `build(app)`, which writes:

- `assets/<app>-icon-{light,dark,tinted,dimensional}.svg` and `<app>-glyph.svg`
- `assets/<app>-wordmark.svg` and the lockups listed in `App.lockups`
- `assets/app-icon/<app>-appicon-{light,dark,tinted}-1024.svg` and `layers/`
- `social/banner-github-1280x640.svg`
- `preview.html`
- `fonts/`: copied from this repository's canonical `fonts/` (OFL 1.1), so the app's
  folder stays self-contained. Don't edit them in the app.

The tile (superellipse, exponent 5), wordmark (Space Grotesk SemiBold, tracking
−0.02em), endorsement (IBM Plex Mono), lockups, banner, and preview page follow
[docs/app-system.md](../docs/app-system.md).

## Using it from an app

`brand/requirements.txt` pins this repository by commit, so builds are reproducible:

```text
kafkade-brand @ git+https://github.com/kafkade/brand@<commit sha>
```

```sh
python3 -m venv /tmp/<app>-brand
/tmp/<app>-brand/bin/pip install -r brand/requirements.txt
/tmp/<app>-brand/bin/python brand/build.py
```

To try local changes before they're merged, install this checkout instead:
`pip install /path/to/kafkade/brand`.

## Exporting PNGs

`build()` writes SVGs only. Export the PNGs the App Store and GitHub need from them, at
their native size, with no transparency:

| PNG | From | Size |
| --- | --- | --- |
| `assets/app-icon/<app>-appicon-{light,dark,tinted}-1024.png` | the matching `.svg` | 1024 × 1024 |
| `social/banner-github-1280x640.png` | `social/banner-github-1280x640.svg` | 1280 × 640 |

The standard renderer is `rsvg-convert` (librsvg: `brew install librsvg` on macOS,
`apt install librsvg2-bin` on Debian and Ubuntu):

```sh
cd brand
for m in light dark tinted; do
  rsvg-convert -w 1024 -h 1024 -b "#000000" \
    "assets/app-icon/<app>-appicon-$m-1024.svg" -o "assets/app-icon/<app>-appicon-$m-1024.png"
done
rsvg-convert -w 1280 -h 640 social/banner-github-1280x640.svg -o social/banner-github-1280x640.png
```

The app-icon SVGs and the banner fill their whole canvas, so the `-b` background only
guards against transparent edges. Check the result has no alpha channel
(`sips -g hasAlpha <file>` on macOS) before adding it to an asset catalog. Renderers
differ slightly in anti-aliasing, so switching renderer changes the PNGs once even when
the SVGs don't; commit that change on its own.

## Changing it

A change here changes every app's outputs the next time its pin moves. Move one app's
pin at a time and review the diff of its generated files.
