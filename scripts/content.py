# SPDX-FileCopyrightText: 2026 Łukasz Gieryk
# SPDX-License-Identifier: MIT

"""Read Markdown content without its file-level SPDX header."""

from pathlib import Path


def read_markdown(path: Path) -> str:
    text = "\n".join(
        line for line in path.read_text(encoding="utf-8").splitlines()
        if not line.strip().startswith("<!-- SPDX-")
    ).strip()
    if not text:
        raise ValueError(f"Empty Markdown content: {path}")
    return text
