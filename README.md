<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# AMI – Almost a Million Ideas

*That Might Accidentally Turn You Into an Engineer*

AMI helps young people turn their ideas and curiosity into things they can
try and develop with an AI collaborator.

## Build participant packages

Use Python 3.10 or later. From this checkout:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python scripts/build.py
```

The build creates a ZIP for each project's available languages in
`dist/downloads/`. To select one project or language:

```bash
.venv/bin/python scripts/build.py --project 001-camera-face-filter
.venv/bin/python scripts/build.py --project 001-camera-face-filter --language pl
```

`--project` and `--language` can be repeated. Paths are resolved relative to
this checkout, so the script can also be called from another working directory.

Each ZIP contains a localized `README.md`, English `AGENTS.md`,
`ATTRIBUTION.md`, applicable license texts, and the project's `assets/` when
provided. The participant instructions combine `owl/instructions.md` with the
project's optional `owl.md`. Attribution comes from their SPDX comments and
accompanying `.license` files. The build reports the combined instruction word
count and warns above 1,000 words.

Project entries follow the [project format](docs/project-format.md).
Common first steps and requirement labels come from `web/loc/<language>.yaml`.

Generated files live in `dist/` and are excluded from Git.
