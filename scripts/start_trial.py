#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Łukasz Gieryk
# SPDX-License-Identifier: MIT

"""Prepare a new AMI trial workspace and optionally open it in an editor."""

import argparse
from pathlib import Path
import shutil
import subprocess
import sys

from content import render_instructions


ROOT = Path(__file__).resolve().parents[1]
NOTICE = (
    "<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->\n"
    "<!-- SPDX-License-Identifier: CC-BY-4.0 -->\n\n"
)
TRIAL_GUIDANCE = """
## This trial

Read `TASK.md` for the initial intention and any stated participant context.
Do not assume the person testing the idea is a teenager or a beginner. If an
adult is testing for another audience, respect that context and distinguish
feasibility findings from evidence about the intended participants.

Follow the small-step approach above. Let the participant's choices guide the
project; the brief is a starting point, not a compulsory feature checklist.
Keep the README's launch instructions current as the project develops.

When explicitly asked to finish the trial and prepare its report, follow
`summarize.md`: clean up, provide and check a rebuild script, commit that work,
then prepare `summary.md` for review. Do not start that process merely because
one milestone is complete.
"""


def create_trial(destination: Path, task: str, language: str) -> None:
    """Read the source material before creating an exclusively new directory."""
    instructions = (ROOT / "owl" / "instructions.md").read_text(encoding="utf-8")
    summary = (ROOT / "docs" / "summarize.md").read_text(encoding="utf-8")
    files = {
        "AGENTS.md": render_instructions(instructions, language).rstrip()
        + "\n\n" + TRIAL_GUIDANCE.strip() + "\n",
        "TASK.md": task.rstrip() + "\n",
        "README.md": NOTICE + """# AMI project trial

The initial task is in [TASK.md](TASK.md). Agent instructions are in
[AGENTS.md](AGENTS.md).

Open this folder in your AI coding tool and start a new conversation with:

> Read AGENTS.md and TASK.md. Help me start this project with a small first
> result I can try. Use my conversation language.

Include any relevant context in the task or opening message: available
equipment, intended use, and whether you are testing for another audience.

When you want to finish the trial, use:

> Follow summarize.md to clean up the project, prepare and verify its rebuild
> script, commit that work, and write summary.md for review.

That process commits the cleanup before writing the report. The report itself
is committed only after its contents have been approved.

The agent will add the project's rebuild and launch commands here as it develops.

AMI instructions are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
They do not determine the license of work you create during the trial.
""",
        "summarize.md": summary,
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    try:
        destination.mkdir()
    except FileExistsError as error:
        raise ValueError(f"Destination already exists; nothing overwritten: {destination}") from error
    try:
        for name, text in files.items():
            with (destination / name).open("x", encoding="utf-8", newline="\n") as output:
                output.write(text)
    except OSError:
        # This directory was created by this invocation, before Git or the editor.
        shutil.rmtree(destination)
        raise


def initialize_history(destination: Path) -> None:
    """Make an initial local checkpoint when Git and an identity are available."""
    git = shutil.which("git")
    if git is None:
        print("Git unavailable; the trial agent can arrange a checkpoint later.", file=sys.stderr)
        return
    result = subprocess.run(
        [git, "-C", str(destination), "rev-parse", "--show-toplevel"],
        capture_output=True, text=True, check=False,
    )
    if result.returncode == 0:
        print("Inside an existing Git repository; checkpoint left to the trial agent.", file=sys.stderr)
        return
    commands = (
        ["init", "--quiet"],
        ["add", "--", "AGENTS.md", "TASK.md", "README.md", "summarize.md"],
        ["-c", "commit.gpgsign=false", "commit", "--quiet", "-m", "Start AMI project trial"],
    )
    for command in commands:
        result = subprocess.run(
            [git, "-C", str(destination), *command], capture_output=True, text=True, check=False,
        )
        if result.returncode:
            print("Initial Git checkpoint incomplete; workspace files are ready.\n"
                  + result.stderr.strip(), file=sys.stderr)
            return
    print("Initial local Git checkpoint saved.")


def open_editor(program: str, destination: Path) -> None:
    command = ["code", "--new-window"] if program in {"vscode", "code"} else [program]
    subprocess.run([*command, str(destination)], check=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", required=True, type=Path, help="New trial directory (must not exist)")
    task_source = parser.add_mutually_exclusive_group(required=True)
    task_source.add_argument("--task", help="Initial task text")
    task_source.add_argument("--task-file", type=Path, help="UTF-8 file containing the initial task")
    parser.add_argument("--language", default="en", choices=sorted(
        path.stem for path in (ROOT / "web" / "loc").glob("*.yaml")
    ), help="Language of AMI website links (conversation language follows the participant)")
    parser.add_argument("--open", dest="editor", metavar="PROGRAM",
                        help="vscode/code for a new VS Code window, or an executable path/name")
    args = parser.parse_args()
    destination = args.dest.expanduser().absolute()
    try:
        task = args.task if args.task is not None else args.task_file.expanduser().read_text(encoding="utf-8")
        if not task.strip():
            raise ValueError("The initial task must not be empty")
        create_trial(destination, task, args.language)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not prepare trial: {error}\n")

    print(f"Trial ready: {destination}")
    try:
        initialize_history(destination)
    except OSError as error:
        print(f"Git checkpoint unavailable; workspace files are ready: {error}", file=sys.stderr)
    if args.editor:
        try:
            open_editor(args.editor, destination)
        except (OSError, subprocess.CalledProcessError) as error:
            print(f"Could not open editor: {error}\n"
                  f"Workspace preserved; open it manually: {destination}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
