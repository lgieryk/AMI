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

`SITE_BASE_URL` in `scripts/build.py` sets the published site address used
for participant README links, Owl links, and license links. The generator
replaces `{{ ami_website_url }}` and `{{ ami_catalogue_url }}` in Owl
instructions with the package-language website URL and the English catalogue
URL, respectively.

## GitHub Pages

The [Pages workflow](../.github/workflows/pages.yml) builds the website and
project ZIPs for pull requests targeting `main` and for pushes to `main`.
Only successful builds of `main` are published. You can also run the workflow
manually from the Actions tab; select `main` to publish.

To enable publication, choose **Settings → Pages → Build and deployment →
Source → GitHub Actions** in the GitHub repository. The workflow uses the
automatic `GITHUB_TOKEN`; no personal access token is needed.

Each deployment replaces the complete site with the contents of `dist/`.
Previous ZIP versions are not retained automatically. Build failures stop
publication, leaving the deployed site in place. Deployments run one at a
time; a new push does not cancel an active deployment. New commits to a pull
request cancel its previous workflow run.
