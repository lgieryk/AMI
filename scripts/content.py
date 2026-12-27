# SPDX-FileCopyrightText: 2026 Łukasz Gieryk
# SPDX-License-Identifier: MIT

"""Shared Markdown reading and Owl instruction rendering."""

from pathlib import Path


SITE_BASE_URL = "https://lgieryk.github.io/AMI/"


def render_instructions(text: str, language: str) -> str:
    return (
        text.replace("{{ ami_website_url }}", f"{SITE_BASE_URL}{language}/index.html")
        .replace("{{ ami_catalogue_url }}", f"{SITE_BASE_URL}en/catalogue.html")
    )


def read_markdown(path: Path) -> str:
    text = "\n".join(
        line for line in path.read_text(encoding="utf-8").splitlines()
        if not line.strip().startswith("<!-- SPDX-")
    ).strip()
    if not text:
        raise ValueError(f"Empty Markdown content: {path}")
    return text
