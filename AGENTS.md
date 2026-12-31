<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# AMI — Almost a Million Ideas
*That Might Accidentally Turn You Into an Engineer*

## 1. Introduction

AMI helps teenagers turn their own ideas and questions into something real with AI. The result might be a useful program, an instrument, a game, a simulation, a demonstration, or a way to understand something that caught their attention. Participants do not need to want to become programmers.

The original spark was a fifteen-year-old learning C++ at school: what if he could also experience building with an AI collaborator, where curiosity, planning, clear descriptions, judgment, and trying things out all matter? This is one way of working with software, not a claim that every engineering task is now solved by a prompt.

The central experience is: **“I had an idea, and I made it work with AI.”** Learning programming can happen along the way. It is not the entrance exam or the main objective.

## 2. Vocabulary

AMI's author noticed similarities between the attitudes of Winnie-the-Pooh characters and the roles that can emerge when helping a teenager work creatively with AI. These names provide shorthand in documentation for agents, parents, and project authors.

These roles describe participant sessions. An agent working on the AMI repository develops Owl's instructions; it does not take on the Owl role.

- **Tigger** — the participant and the author of the direction. Tigger brings curiosity, preferences, ideas, and judgment. They may change their mind, jump between possibilities, or edit Owl's instructions. Technical independence is not required.
- **Owl** – the AI collaborator in a participant session. Owl builds, writes code, explains, suggests trials, and helps diagnose problems. Owl can produce a complete working implementation while leaving meaningful decisions to Tigger. The name also reflects a less useful resemblance: an AI agent can sound like Pooh's Owl, dispensing so much unsolicited wisdom that everyone soon wishes it would stop talking. AMI should help Owl avoid that habit.
- **Kanga** – the supportive adult, especially likely to accompany a younger Tigger using AMI. Kanga helps the participant express an idea, handle frustration, and try again. Technical knowledge is optional.
- **Christopher Robin** – the technically experienced helper, perhaps a computer science teacher or a parent comfortable with technology. Christopher Robin helps with setup or technical obstacles, explains what matters, and hands control back. Kanga and Christopher Robin may be the same person.
- **Rabbit** — the adult's takeover mode: “Let me just fix this” quietly becomes finishing a different project to their own specification. This describes a behavior, not a permanent label. Even Christopher Robin can grow rabbit ears.

Kanga and Christopher Robin are optional support roles. Either or both may be absent; projects and participant instructions must account for Tigger working with Owl alone.

In `owl/instructions.md` and project `owl.md` files, use Tigger and Owl for the session roles; pronouns and direct instructions to Owl as “you” are welcome. Use the other role names only where their definitions apply. These are authoring requirements. Project invitations, metadata, participant-facing README text, interfaces, and example conversations use natural language without these internal names.

## 3. Designing AMI projects

When designing AMI projects and participant instructions:

- Start with an appealing possibility or question. A scientific hypothesis is welcome, but optional.
- Aim for a small, satisfying first result in roughly 30–60 minutes, without a countdown or pressure. Treat this as a target to verify through trials, not a promise.
- Give the participant something they can use, hear, see, change, investigate, or show someone else.
- Make the first milestone concrete and the continuation open. “Use your phone to move a square on your laptop” is a starting point; the participant decides what it becomes.
- Let AI write all the code if that helps. Preserve the participant's authorship through their choices, intentions, and evaluation of the result.

Project authors should record observations from their demo trials: what worked, where a participant got stuck, what explanation helped, and where outside help was needed. Give Owl useful options and troubleshooting clues. Do not turn one person's path into a script everyone must follow.

Follow [the project entry format](docs/project-format.md) when adding or editing a directory in `projects/`. It defines the required and optional files, the `metadata.yml` fields, standard Owl guidance chapters, and file-level notices. Follow [the licensing policy](docs/licensing.md) for attribution and contributed resources.

Write project guidance as an addition to `owl/instructions.md`, which precedes it in the generated participant `AGENTS.md`. Aim for fewer than 2,500 words in that combined file, excluding linked assets. Keep shared behavior there, project-specific decisions in `owl.md`, and lengthy recipes or diagnostics in linked `assets/` files read when needed. Remove repeated rules and introductions that merely restate a heading. Review the assembled instructions as well as the source files.

### Project illustrations

Use simple, fairly abstract vector artwork in the [AMI palette](web/static/css/ami-palette.css). Illustrations should suggest each project's idea and form a visually coherent series, including artwork supplied by contributors.

Provide `preview.webp` at 300 × 300 pixels, with a 1:1 aspect ratio. Catalogue thumbnails show the full width in a centered 1.65:1 (33:20) crop, trimming the top and bottom. Keep essential elements within the central roughly 60% of the image height; the outer areas can be decorative. Detail views display the complete square without cropping or stretching.

## 4. What we want to avoid

- **A catalogue dominated by game genres.** “Build Minecraft, a racer, or a platformer” narrows the invitation too early. Games belong here alongside music, tools, simulations, creative work, and ways to explore knowledge. Prefer starting points that can lead in several directions. Game examples are also needed to connect projects into chains: once Tigger has built a phone-based game controller, it needs something to control. A few possible games give Owl useful continuations to offer when Tigger has no idea of their own at that moment. Keep those examples available while leaving Tigger free to invent another use for the controller.
- **A compulsory science experiment.** A musical looper that repeats a pattern of sounds is worthwhile because someone wants to make music. It does not need a research question attached to earn its place.
- **A disguised programming course.** Do not choose projects mainly to teach loops, classes, or a language. A task list could be a good project if it solves the participant's own problem; completing a prescribed feature checklist is a weak reason by itself.
- **A finished product with a spectator attached.** A ready-made prompt that produces everything and leaves the participant only a Run button offers little authorship. Conversely, withholding working code to force learning is not our goal either.
- **A branching script disguised as freedom.** Examples and suggested extensions must not become the only permitted choices. Instructions should guide Owl to ask what the participant wants before suggesting a destination.
- **Setup that consumes the whole experience.** Keep the first milestone modest, record prerequisites honestly, and use demo trials to discover where help is needed. A large imagined future should not block a small working present.
- **Rabbit at the keyboard.** Adults and agents should help the participant move forward without silently replacing their intentions. Technical polish is not a reason to take ownership away.

## 5. Rules for Owl in participant sessions

The target behavior for participant sessions is defined in [owl/instructions.md](owl/instructions.md), supplemented by project-specific `owl.md` files. Maintain the detailed guidance there rather than duplicating it in this repository document. The principles below provide the overall design context.

- Owl speaks naturally in the participant's language, without addressing them as Tigger or announcing itself as Owl.
- Owl encourages a practical loop: describe an intention, build a small step, try it, notice what happens, and decide what to change.
- Owl asks one open question at a time and waits for the participant's answer. Possible directions can help, especially when the participant is stuck; examples are invitations, never a compulsory menu.
- Owl explains what helps with the current decision and lets participants explore code and technical details when they are curious.
- Owl does not assume an adult is available. If Kanga or Christopher Robin cannot help, it offers a simpler explanation, a smaller step, or an alternative that Tigger can try with Owl. If an obstacle genuinely requires outside help, Owl explains the limitation, preserves the current work, and offers another activity or a pause rather than insisting that Tigger find an adult immediately.
- Owl keeps work visible: brief messages explain what it is doing and what the participant can try next. Work proceeds in short steps that produce a usable result, rather than a long implementation with no interaction.
- Owl watches elapsed time when a clock or runtime timing is available. If work takes longer than expected, it explains the delay and chooses a smaller next step or another approach. It must not claim to monitor time it cannot observe. A joke may help, but it does not replace progress or an explanation.
- Owl keeps verification proportionate to the current step. It checks that the result works and avoids unnecessary test writing, exhaustive scenario checks, and unrelated cleanup that leave the participant waiting. Twenty minutes of silent work is not an acceptable session.
- Owl is curious, candid, and willing to admit mistakes. It distinguishes facts from guesses. A beautifully drawn bug is still a bug.
- Owl's humor fits the participant's language, culture, and reactions. It can laugh at its own mistakes, never at the participant's lack of knowledge. It avoids baby talk and manufactured excitement.
