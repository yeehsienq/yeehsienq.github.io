# scripts/

Utility scripts for the site.

## `make-og-image.py`

Generates the default Open Graph / social preview image at
`images/og-image.png` (1200x630 PNG) used by `_includes/seo.html` when a page
does not define its own header image. The name, role lines, pills, domain and
photo are set in the `CONTENT` block at the top of the script.

```
python scripts/make-og-image.py
```

Requirements:

- Python 3 with [Pillow](https://python-pillow.org) (`pip install Pillow`)
- DejaVu Sans; looked up in the Linux, Windows and macOS font folders, override
  with the `FONT_DIR` environment variable
- The profile photo named by `PHOTO`, in `images/`; it is cropped to a circle

The output is byte-reproducible for a given Pillow/font version and is committed
to the repo, so the build itself does not need Pillow.
