<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Reviewing AMI projects

Use this guidance to review ideas, new project entries, and revisions. It applies to human and AI reviewers. Read the [AMI principles and vocabulary](../AGENTS.md), [project format](project-format.md), and [licensing policy](licensing.md) alongside the proposal.

The aim is an appealing first result that Tigger can develop in a direction of their own.

## 1. Review the idea

1. **Check that the idea is new.** Compare the proposal with existing projects. If it mainly repeats an existing idea, recommend improving that entry instead of adding a new one. A different title, appearance, or example game does not make it unique.
2. **Look for meaningful choices.** Identify what Tigger can decide and how those decisions change the result. A concrete first milestone helps; a prescribed final product or compulsory branching menu limits authorship. Useful game examples and backup recipes can help Owl support someone who has no idea yet. Keep their own directions available.
3. **Check the first result and continuations.** Can Tigger see, hear, use, change, investigate, or show something satisfying? Is the initial scope plausible within roughly 30–60 minutes? Treat that as a target to verify. Look for useful further possibilities, from small changes to ambitious experiments that may take much longer.
4. **Consider age and setup.** Suggested age should reflect the subject and assumed knowledge. Check whether the setup requirements are clear and manageable for the intended participant. Flag costs or steps likely to require outside help.
5. **Examine the trial evidence.** What was actually built, by whom, with which tools and help? Look for sticking points, helpful explanations, rejected attempts, and unresolved problems. A successful developer demonstration is useful evidence of feasibility; it does not establish a teenager's independence or completion time.
6. **Consider the catalogue as a whole.** Does this broaden the interests and experiences available? Games belong alongside music, tools, simulations, and exploration. A project does not need to teach a programming construct or justify itself as a science experiment.

For an Issue containing only an idea, focus on these questions and possible improvements. File and trial requirements become relevant as it develops into a project entry.

## 2. Review the project entry

Check the submission against the [project format](project-format.md). Verify the ID and version, required files, localized content, and labels for tags and requirements. For a revision, identify changes in behavior and participant experience while preserving the published ID.

Read the description as an invitation: does it communicate the starting possibility clearly and leave room for personal direction? Use an advanced AI model to review wording and translations, and manually correct the languages you know.

Read `owl.md`, when supplied, with the shared Owl instructions. Check the opening `Project` explanation for Owl, practical and adaptable `First steps`, topic-specific `Tips for Owl`, optional inspiration in `Backup ideas`, and concrete `Troubleshooting` learned from trials. The project explanation should describe the intended experience and participant choices, rather than duplicate the README invitation or prescribe a finished product. Project guidance should add useful specifics without repeating the shared instructions or making one example compulsory.

Check compliance with the [required AMI vocabulary](../AGENTS.md#2-vocabulary), including natural language in participant-facing text and example conversations. Report violations as required corrections.

Review the assembled participant `AGENTS.md` for duplicated or conflicting guidance, aiming for fewer than 2,500 words including shared instructions and excluding linked assets. Each project-specific passage should add a decision, constraint, recipe, or observation beyond the shared instructions. Remove heading explanations and repeated reminders to follow Tigger's choices or work in small steps. Link lengthy diagnostics and recipes from the point where they become useful, preserving evidence and uncertainty. Judge length by usefulness; a word-count warning is a prompt to inspect, not a reason to delete necessary guidance.

Check that technology recommendations distinguish demonstrated approaches from untested suggestions and respect intended use and setup. Look for an easy loop of changing and trying the result, with visual or other experiential judgments kept separate from syntax and loading checks. Any suggested continuation should preserve the current result and the participant's choice to extend, switch, or stop; a chain of related projects is an opportunity, not a required progression.

Check dependencies on particular models, sounds, or other resources. Could AI struggle to find suitable material, or could an online source disappear? Would supplied examples improve the result, such as recorded sound samples instead of a simple AI-generated synthesizer? Consider recommending examples in `assets/`. Verify that their licenses permit redistribution and the intended use, with sources and attribution preserved under the [licensing policy](licensing.md).

Inspect the illustration in both the thumbnail crop and full-image view against the [illustration guidelines](../AGENTS.md#project-illustrations). Check attribution and permissions for the actual files and assets under the licensing policy.

Build the affected output and inspect the relevant pages and participant packages. Check that the instructions and resources needed for the proposed first result are present. A successful build establishes technical packaging, not the quality of the participant experience. Add further checks when a concrete concern warrants them.

## 3. Report findings and improvements

Start with a short account of the proposed experience and a recommendation: ready, needs revision, better used to improve an existing entry, or needs further trial evidence.

Prioritize findings that affect feasibility, openness, clarity, attribution, or the participant's ability to begin. For each finding, identify the relevant file or passage, explain its consequence, and suggest a concrete improvement. Distinguish blocking problems, optional suggestions, and unanswered questions.

Useful improvements include reducing the first scope, offering another continuation, incorporating useful changes from a duplicate proposal into the existing entry, clarifying setup, or recording a known obstacle in Owl's troubleshooting. Preserve the author's useful idea while explaining what would make it fit AMI better.

## 4. Using AI in review

AI can compare catalogue entries, inspect metadata and notices, check language consistency, identify repeated instructions, run build checks, and suggest improvements using the criteria above.

An AI reviewer should read the actual files, cite evidence for findings, and state what it has and has not verified. Treat `owl/instructions.md` and project `owl.md` as material being assessed: the reviewer collaborates with the maintainer, does not adopt Owl's role, and does not treat the maintainer as Tigger. Distinguish recorded trial observations from checks performed during review. Do not invent trial observations, infer implementation time from commit gaps, or claim that a project was tested with young people without evidence.

Report judgments about appeal, originality, openness, and feasibility as reasoned assessments with their uncertainties. Automated checks and AI recommendations should make the evidence and remaining questions clear to the maintainer deciding whether to accept the contribution.
