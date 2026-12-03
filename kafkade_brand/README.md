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

## Changing it

A change here changes every app's outputs the next time its pin moves. Move one app's
pin at a time and review the diff of its generated files.
