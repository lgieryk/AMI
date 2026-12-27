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

`SITE_BASE_URL` in `scripts/content.py` sets the published site address used
for participant README links, Owl links, and license links. The generator
replaces `{{ ami_website_url }}` and `{{ ami_catalogue_url }}` in Owl
instructions with the package-language website URL and the English catalogue
URL, respectively.

## Project trials

Use the standard-library-only trial script with Python 3.10 or later; installing
the website dependencies is not necessary:

```bash
python3 scripts/start_trial.py \
  --dest ../ami-trials/camera-theremin-01 \
  --task "Build a virtual theremin controlled by hand movements in a webcam." \
  --language pl \
  --open vscode
```

Alternatively, pass `--task-file /path/to/idea.md` with a UTF-8 task description
instead of `--task`. Include any known equipment, intended first result, and
whether the tester is an adult preparing a project for someone else. The task
may be in any language. `--language` selects the AMI website links (default:
`en`); Owl follows the participant's conversation language.

The destination must not exist, even as an empty directory. Relative destination
and task-file paths are resolved from the caller's working directory; AMI source
files are found relative to the script. The workspace contains:

```text
camera-theremin-01/
├── AGENTS.md
├── TASK.md
├── README.md
└── summarize.md
```

`AGENTS.md` uses the current shared Owl instructions and the same AMI link
renderer as participant packages, with brief trial guidance. `TASK.md` contains
the supplied task. The script copies [the closing instructions](summarize.md)
to `summarize.md` and adds opening and closing prompts to `README.md`. There is
no trial metadata file or prebuilt application.

When Git is available outside an existing repository, the script initializes a
local repository and attempts an initial commit using the configured identity.
It does not configure an identity. If Git or the commit is unavailable, the
workspace is still usable and the script reports the limitation. Inside an
existing repository it leaves staging and checkpointing to the trial agent.

Omit `--open` to create the workspace without opening an editor. `--open vscode`
and `--open code` run `code --new-window`; the `code` command must be on PATH.
Other values name an executable, passed the destination as its only argument.
Executable paths may contain spaces; shell commands and embedded arguments are
not interpreted. The script waits for that command to return, so use a launcher
that returns after opening its window. Editor failures leave the workspace intact.
Opening an editor does not automatically start an AI conversation; use the
README's opening prompt.

Try the idea in the new conversation, then explicitly request the closing
process. That agent cleans up the working project, prepares and verifies a
rebuild script, commits that work, and writes a concise `summary.md` for review.
Use the findings and proposed task description to prepare an AMI catalogue
entry; optional extensions remain separate from the base project.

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
