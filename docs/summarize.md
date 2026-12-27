<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Finish an AMI project trial

Instructions for the agent finishing a trial. In a trial workspace, keep this
file as `summarize.md` alongside `AGENTS.md`, `TASK.md`, and `README.md`.
The resulting report is a separate `summary.md` file.

## 1. Clean up the project and commit

Inspect the project files and Git status. Before removing anything, establish
how to restore the necessary components. Remove unnecessary temporary
directories, caches, local environments, and downloaded models or similar
resources that can be downloaded again, from both the working directory and
tracked files. Preserve source code, the participant's work, and unique
materials. If a resource's source or restoration is uncertain, keep it and
briefly record the limitation. Update `.gitignore`; do not rewrite Git history.

Prepare a script that restores the missing dependencies, environment, models,
and resources so the project can run again. Record the necessary sources,
versions, and checksums where available; preserve required licensing notices.
The script should support repeated use without losing the participant's work.
Add brief rebuild and launch commands and prerequisites to the README.

Run the rebuild from the cleaned state and check the project's basic behavior.
Keep restored environments and resources out of Git. If verification is blocked,
record what remains unchecked. Review the diff and commit the cleanup, script,
and instructions before writing the report. This cleanup commit is part of the
task; committing the subsequent report requires approval of its contents.

## 2. Write a concise report

Write `summary.md` in the current conversation language, covering only the main
project. Be as concise as possible: short sentences, concrete results and
lessons, no repetition or full activity log. Preserve facts important for
repeating the trial.

Include:

1. The goal, starting point, result, and participants. Distinguish a beginner
   participant from an experienced adult testing an idea. Explain the limits
   of conclusions about the intended audience. Identify the model only from
   available evidence.
2. The main stages in session order: the participant's proposal, the agent's
   action, and the result. Give time to the first usable result and total
   project work time, excluding unrelated discussion; separate setup,
   implementation, and verification where the evidence allows. Round times to
   whole minutes; use "<1 min" for shorter durations. Distinguish measurements
   from estimates and state uncertainty or a range. Write "unknown" when there
   is no basis. Never derive coding time from gaps between commits. Report
   cleanup and rebuilding separately from the trial time.
3. Technologies used and genuinely considered: only material benefits, costs,
   and the influence of the participant's requests. Separate new suggestions
   from session decisions. For a "simpler" alternative, say in what respect
   and whether it was tested.
4. The main problems, rejected attempts, feedback, and supplied materials,
   including how they changed the solution. Distinguish working code from
   an accepted result.
5. The actual final state, checked against files and Git history, verification
   performed, and remaining unknowns. Do not describe temporary checks as a
   retained test suite or equate commits with work stages. Identify the cleanup
   commit and the rebuild verification result.
6. The most useful guidance for an agent repeating the trial or preparing
   `owl.md`: the first result, participant decisions, obstacles, and helpful
   approaches. Add 2–3 optional ideas for further development that Tigger could
   explore after the base project. Clearly separate them from the base plan
   and completed work.

Finish by proposing an improved task description suitable as input for creating
AMI project metadata. The current conversation language is sufficient. Briefly
describe an appealing starting point, a small first result, and room for the
participant's own decisions. Ground it in the trial findings; do not promise
unverified feasibility or present optional extensions as part of the base
scope. Do not generate `metadata.yml` yet.

Prepare the report for review and stop before committing it. Commit the report
only after its contents have been approved.
