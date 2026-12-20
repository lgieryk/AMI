<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Development

## Build and preview

Use Python 3.10 or later. From this checkout:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python scripts/build.py
.venv/bin/python scripts/preview.py
```

Open <http://127.0.0.1:8000/>. The build creates translated HTML pages,
catalogue indexes, and a ZIP for each project's available languages under
`dist/`. To build a selection of projects or languages:

```bash
.venv/bin/python scripts/build.py --project 001-camera-face-filter
.venv/bin/python scripts/build.py --project 001-camera-face-filter --language pl
```

`--project` and `--language` can be repeated. Paths are resolved relative to
this checkout, so the script can also be called from another working directory.
Each website build replaces `dist/` after successful generation. Use
`--packages-only` to update ZIPs in `dist/downloads/` without rebuilding the
website. The preview server accepts `--port` (default: `8000`).
