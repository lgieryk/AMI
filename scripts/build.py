#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Łukasz Gieryk
# SPDX-License-Identifier: MIT

"""Build the static AMI website and standalone participant ZIPs."""

import argparse
from dataclasses import dataclass
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import quote
from zipfile import ZIP_DEFLATED, ZipFile

import yaml
from jinja2 import TemplateError

from content import read_markdown
from website import build_site


ROOT = Path(__file__).resolve().parents[1]
SOURCE_BASE_URL = "https://github.com/lgieryk/AMI/blob/main/"
SITE_BASE_URL = "https://lgieryk.github.io/AMI/"
LICENSE_BASE_URL = SITE_BASE_URL + "licenses/"


@dataclass
class Notice:
    source: str
    copyrights: list[str]
    licenses: list[str]
    extra: str


def spdx_values(text: str, field: str) -> list[str]:
    values = []
    for line in text.splitlines():
        marker = f"{field}:"
        if marker in line:
            value = line.split(marker, 1)[1].strip()
            value = value.removesuffix("-->").removesuffix("*/").removesuffix("#}").strip()
            if value and value not in values:
                values.append(value)
    return values


def read_notice(root: Path, path: Path) -> Notice:
    sidecar = path.with_name(path.name + ".license")
    notice_path = sidecar if sidecar.is_file() else path
    try:
        text = notice_path.read_text(encoding="utf-8")
    except UnicodeError as error:
        raise ValueError(f"Missing readable notice for {path.relative_to(root)}") from error
    licenses = spdx_values(text, "SPDX-License-Identifier")
    if not licenses:
        raise ValueError(f"Missing SPDX-License-Identifier in {notice_path.relative_to(root)}")
    for identifier in licenses:
        if not re.fullmatch(r"[A-Za-z0-9.+-]+", identifier):
            raise ValueError(f"Expected a single license identifier: {identifier}")
        if not (root / "LICENSES" / f"{identifier}.txt").is_file():
            raise ValueError(f"Missing LICENSES/{identifier}.txt")
    extra = ""
    if notice_path == sidecar:
        extra = "\n".join(
            line for line in text.splitlines() if not line.startswith("SPDX-")
        ).strip()
    return Notice(
        path.relative_to(root).as_posix(),
        spdx_values(text, "SPDX-FileCopyrightText"),
        licenses,
        extra,
    )


def word_count(text: str) -> int:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"^\s*(?:#{1,6}\s+|[-*+]\s+|\d+\.\s+)", "", text, flags=re.M)
    return len(text.split())


def markdown_text(text: str) -> str:
    """Keep localized metadata as text rather than interpreting Markdown or HTML."""
    text = text.replace("\\", "\\\\")
    return re.sub(r"([`*_\[\]<>#!|])", r"\\\1", text)


def required_text(mapping: dict, key: str, source: str) -> str:
    value = mapping.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{source}: expected non-empty text for {key}")
    return value.strip()


def load_mapping(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path.name}: expected a YAML mapping")
    return data


def render_instructions(text: str, language: str) -> str:
    return (
        text.replace("{{ ami_website_url }}", f"{SITE_BASE_URL}{language}/index.html")
        .replace("{{ ami_catalogue_url }}", f"{SITE_BASE_URL}en/catalogue.html")
    )


def render_readme(metadata: dict, language: str, locale: dict,
                  getting_started: str) -> str:
    content = metadata["content"][language]
    labels = locale["package"]
    parts = [
        "# " + markdown_text(required_text(content, "title", language)),
        markdown_text(required_text(content, "description", language)),
    ]
    requirements = metadata.get("requirements", [])
    if not isinstance(requirements, list) or not all(isinstance(item, str) for item in requirements):
        raise ValueError("requirements must be a list of identifiers")
    if requirements:
        parts.append("## " + labels["requirements_heading"])
        parts.append("\n".join(
            "- " + markdown_text(required_text(locale["requirements"], item, language))
            for item in requirements
        ))
    prerequisites = content.get("prerequisites")
    if prerequisites:
        parts.extend([
            "## " + labels["prerequisites_heading"],
            markdown_text(required_text(content, "prerequisites", language)),
        ])
    parts.extend([
        "## " + labels["getting_started_heading"],
        getting_started,
        f"{labels['website_label']} <{SITE_BASE_URL}{language}/index.html>",
        f"[{labels['attribution_label']}](ATTRIBUTION.md)",
    ])
    return "\n\n".join(parts) + "\n"


def render_attribution(records: list[tuple[str, Notice]], labels: dict) -> str:
    parts = ["# " + labels["attribution_label"], "", labels["attribution_intro"]]
    previous_output = None
    for output, notice in records:
        if output != previous_output:
            parts.extend(["", "## " + output, ""])
            previous_output = output
        licenses = ", ".join(
            f"[{identifier}]({LICENSE_BASE_URL}{quote(identifier)}.txt)"
            for identifier in notice.licenses
        )
        details = " · ".join([licenses, *(f"© {value}" for value in notice.copyrights)])
        source = f"[{notice.source}]({SOURCE_BASE_URL}{quote(notice.source)})"
        line = f"- {labels['source_label']}: {source} — {details}"
        if notice.extra:
            line += " · " + " · ".join(notice.extra.splitlines())
        parts.append(line)
    return "\n".join(parts) + "\n"


def build_project(root: Path, project_id: str, selected_languages: list[str] | None,
                  output_root: Path | None = None) -> list[Path]:
    if not re.fullmatch(r"[0-9]+-[a-z0-9]+(?:-[a-z0-9]+)*", project_id):
        raise ValueError(f"Invalid project ID: {project_id}")
    project = root / "projects" / project_id
    metadata_path = project / "metadata.yml"
    metadata = load_mapping(metadata_path)
    version = required_text(metadata, "version", project_id)
    if not re.fullmatch(r"[0-9]+\.[0-9]+", version):
        raise ValueError(f"{project_id}: version must have the form major.minor")
    content = metadata.get("content")
    if not isinstance(content, dict) or not content:
        raise ValueError(f"{project_id}: content must contain localized entries")
    languages = sorted(set(selected_languages)) if selected_languages else sorted(content)
    for language in languages:
        if not isinstance(language, str) or not re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]+)*", language):
            raise ValueError(f"Invalid language code: {language}")
        if language not in content or not isinstance(content[language], dict):
            raise ValueError(f"{project_id}: no content for {language}")

    instruction_paths = [root / "owl" / "instructions.md"]
    if (project / "owl.md").is_file():
        instruction_paths.append(project / "owl.md")
    instruction_notices = [read_notice(root, path) for path in instruction_paths]
    instruction_template = "\n\n".join(
        read_markdown(path) for path in instruction_paths
    ) + "\n"
    count = word_count(render_instructions(instruction_template, languages[0]))
    print(f"{project_id}: AGENTS.md has {count} words")
    if count > 1000:
        print(f"Warning: {project_id} exceeds the 1,000-word review threshold.", file=sys.stderr)

    metadata_notice = read_notice(root, metadata_path)
    assets = {}
    asset_records = []
    assets_dir = project / "assets"
    if assets_dir.is_symlink():
        raise ValueError(f"{project_id}: assets must be a local directory")
    if assets_dir.exists():
        for path in sorted(assets_dir.rglob("*")):
            if path.is_symlink():
                raise ValueError(f"Symlink in assets: {path.relative_to(project)}")
            if not path.is_file():
                continue
            output = path.relative_to(project).as_posix()
            assets[output] = path.read_bytes()
            if path.name.endswith(".license"):
                if not path.with_name(path.name[:-len('.license')]).is_file():
                    raise ValueError(f"Orphan notice: {output}")
            else:
                asset_records.append((output, read_notice(root, path)))

    destination = (output_root or root / "dist") / "downloads"
    destination.mkdir(parents=True, exist_ok=True)
    results = []
    for language in languages:
        locale_path = root / "web" / "loc" / f"{language}.yaml"
        locale = load_mapping(locale_path)
        locale_notice = read_notice(root, locale_path)
        getting_started_path = root / "web" / "pages" / language / "getting-started.md"
        getting_started = read_markdown(getting_started_path)
        readme_notices = [metadata_notice, locale_notice,
                          read_notice(root, getting_started_path)]
        records = (
            [("AGENTS.md", notice) for notice in instruction_notices]
            + [("README.md", notice) for notice in readme_notices]
            + asset_records
        )
        files = {
            "AGENTS.md": render_instructions(instruction_template, language).encode("utf-8"),
            "README.md": (
                render_readme(metadata, language, locale, getting_started)
            ).encode("utf-8"),
            "ATTRIBUTION.md": (
                render_attribution(records, locale["package"])
            ).encode("utf-8"),
            **assets,
        }
        for identifier in sorted({identifier for _, notice in records for identifier in notice.licenses}):
            files[f"LICENSES/{identifier}.txt"] = (root / "LICENSES" / f"{identifier}.txt").read_bytes()
        output = destination / f"{project_id}-{version}-{language}.zip"
        with tempfile.TemporaryDirectory(prefix=".ami-package-", dir=destination) as temporary:
            archive = Path(temporary) / output.name
            with ZipFile(archive, "w", compression=ZIP_DEFLATED) as package:
                for name, data in sorted(files.items()):
                    package.writestr(name, data)
            archive.replace(output)
        results.append(output)
        print(f"Created downloads/{output.name}")
    return results


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", action="append", help="Project ID; repeat to select several (default: all)")
    parser.add_argument("--language", action="append", help="Language code; repeat to select several (default: all available)")
    parser.add_argument("--packages-only", action="store_true", help="Update ZIPs without rebuilding the website")
    args = parser.parse_args()
    project_ids = list(dict.fromkeys(args.project or sorted(path.parent.name for path in (ROOT / "projects").glob("*/metadata.yml"))))
    if not project_ids:
        parser.error("No projects found")
    try:
        if args.packages_only:
            for project_id in project_ids:
                build_project(ROOT, project_id, args.language)
        else:
            with tempfile.TemporaryDirectory(prefix=".ami-build-", dir=ROOT) as temporary:
                output = Path(temporary) / "dist"
                output.mkdir()
                for project_id in project_ids:
                    build_project(ROOT, project_id, args.language, output)
                build_site(ROOT, output, project_ids, args.language, load_mapping, read_notice)
                previous = Path(temporary) / "previous-dist"
                destination = ROOT / "dist"
                if destination.exists():
                    destination.rename(previous)
                try:
                    output.rename(destination)
                except OSError:
                    if previous.exists():
                        previous.rename(destination)
                    raise
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError, TemplateError) as error:
        print(f"Build failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
