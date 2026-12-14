<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# AMI – Almost a Million Ideas

*That Might Accidentally Turn You Into an Engineer*

AMI helps young people turn their ideas and curiosity into things they can
try and develop with an AI collaborator.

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

Pages are rendered at build time. Shared layouts live in `web/templates/`;
the complete content of About lives in
`web/pages/<language>/about.html.j2`. Edit each language's page directly to
change its text, HTML layout, illustrations, and locally relevant guidance.
These pages extend `page.html.j2`, which supplies the shared layout and title.
Store illustrations in `web/static/images/` with their file-level license
notices; reference them as `../assets/images/<filename>` in page HTML.
Language versions can develop independently, including country-specific
sections where useful.

Getting started is written in `web/pages/<language>/getting-started.md`.
The build renders this Markdown inside the shared page layout and inserts
the same content into each participant ZIP's localized `README.md`.

The entry page chooses a saved language preference, then the browser's
language, with English as the fallback. The language selector links to
complete translated pages. Relative URLs support hosting under a subdirectory,
including a GitHub Pages project site. Publish the contents of `dist/`.

Each language also has a `catalogue.html` page with the complete project list,
descriptions, requirements, and package links available without JavaScript.
It is linked from the footer beside the credits page. Website credits group
authors and licenses by shared AMI material and numbered projects, with
illustration and asset attribution derived from the existing file notices.

Each ZIP contains a localized `README.md`, English `AGENTS.md`,
`ATTRIBUTION.md`, applicable license texts, and the project's `assets/` when
provided. The participant instructions combine `owl/instructions.md` with the
project's optional `owl.md`. Attribution comes from their SPDX comments and
accompanying `.license` files. The build reports the combined instruction word
count and warns above 1,000 words.

Project entries follow the [project format](docs/project-format.md).
Requirement and tag labels, headings, and short interface text come from
`web/loc/<language>.yaml`. Translation keys must match across
the selected languages; every published project needs Polish and English
descriptions. Website topic levels are derived from `suggested_age`: up to 10
is Curious, 11–14 Explorer, and 15 or older Einstein. Projects without an age
have no level badge.

Generated files live in `dist/` and are excluded from Git.
