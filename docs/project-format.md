<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# AMI project format

## 1. Files and identity

Each catalogue project occupies one directory in `projects/`, for example:

```text
projects/001-some-project/
├── metadata.yml
├── owl.md                 # optional, project-specific Owl guidance
├── preview.webp           # required, catalogue illustration
├── preview.webp.license   # copyright and license of the illustration
└── assets/                # optional, resources for the participant
```

The directory name is the project ID. Use a numeric prefix and a descriptive lowercase English slug separated by hyphens, and keep the ID stable after publication.

For commits adding or modifying a single project, use the subject format
`<number>-<version>-<slug>: <short description>`, taking the number and slug
from the project ID and the version from the resulting `metadata.yml`.
For example: `002-1.1-ar-pet: add pictogram markers and clarify tunnel setup`.
Commits spanning several projects may depart from this format and use a
subject describing the shared change.

| Path | Required | Format |
| --- | --- | --- |
| `metadata.yml` | Yes | UTF-8 YAML following the schema below. |
| `preview.webp` | Yes | WebP image, 300 × 300 pixels. |
| `preview.webp.license` | Yes | UTF-8 copyright and license notice for the illustration. |
| `owl.md` | No | UTF-8 Markdown containing project-specific Owl instructions in English. |
| `assets/` | No | Directory of project resources and their required accompanying files. |

## 2. Metadata fields

Use UTF-8 YAML with a mapping at its root. Field names are case-sensitive. Localized text fields contain plain text, not HTML or Markdown.

| Field | Type | Required | Meaning |
| --- | --- | --- | --- |
| `version` | Quoted string | Yes | Two non-negative integers separated by a dot, for example `"1.0"`. |
| `categories` | List of strings | No | Reserved category identifiers. An empty list is valid. |
| `tags` | List of strings | No | Descriptive identifiers. |
| `suggested_age` | Positive integer | No | An approximate age hint for entering the subject, not a hard restriction or a programming difficulty rating. |
| `requirements` | List of strings | No | Equipment or setup identifiers from the incrementally maintained vocabulary. |
| `content` | Non-empty mapping of language codes | Yes | Localized entries keyed by language code, such as `pl` or `en`, with no fixed language count. |
| `content.<lang>` | Mapping | For each included language | Contains the localized fields below. |
| `content.<lang>.title` | Non-empty string | Yes | Short project title. |
| `content.<lang>.description` | Non-empty string | Yes | Localized project description. |
| `content.<lang>.prerequisites` | String | No | Localized knowledge or skill prerequisites. |

Each included language requires its own `title` and `description`. Add further languages as additional keys under `content`.

Increment the minor version component for small corrections. A major change signals that Owl should suggest a package update; detailed update rules remain to be agreed.

The requirements vocabulary grows as projects introduce new identifiers. Its localized labels belong in `web/loc/<lang>.yaml` files.
Tag labels also belong in these files, under `tags`.

The catalogue derives topic levels from `suggested_age`: up to 10 is Curious,
11–14 is Explorer, and 15 or older is Einstein. Projects without a suggested
age have no topic-level badge.

## 3. File notices

Keep copyright and licensing information with each file, following the [licensing policy](licensing.md).

Text files use `SPDX-FileCopyrightText` and `SPDX-License-Identifier` in comments appropriate to their format. Files that cannot contain comments, such as images or audio, use a sibling `<filename>.license` file, including the original extension. `preview.webp.license` covers `preview.webp`; apply the same convention to resources in `assets/`.

Each notice identifies the applicable license using an exact SPDX identifier whose text is stored in root `LICENSES/`. Preserve supplied copyright notices, source information for external resources, and descriptions of modifications when applicable.

## 4. Owl guidance chapters

Organize `owl.md` under these level-two headings, in this order:

| Heading | Contents |
| --- | --- |
| `Project` | A short explanation for Owl of the project idea, intended participant experience, and scope. |
| `First steps` | A suggested sequence from the first visible result to initial additions, which can be adapted or replaced. |
| `Tips for Owl` | Topic-specific techniques, approaches demonstrated in earlier trials, and observations, without prescribing a mandatory stack. |
| `Backup ideas` | Concrete example ideas and short recipes for participants who need inspiration, offered as optional starting points to adapt. |
| `Troubleshooting` | Known project-specific failures and remedies. |

Use the [required AMI vocabulary](../AGENTS.md#2-vocabulary) in guidance for Owl. Here, “you” addresses Owl during a session.

The `Project` chapter addresses Owl, rather than repeating the localized invitation generated in the participant's README. In a few sentences, explain what the participant can explore, how their choices shape the result, and any important scope constraints. Do not prescribe a final product or put the implementation recipe here; that belongs in the following chapters.

Describe technology options in `Tips for Owl` when helpful. Distinguish approaches that actually worked in trials from untested suggestions, and allow for the participant's preferred use and available environment. Keep the first route small, provide concrete alternatives when useful, and distinguish technical correctness from the participant's judgment of the result.

The generated participant `AGENTS.md` contains `owl/instructions.md` first, followed by the project's `owl.md` when provided. Keep reusable behavior in the shared file: do not repeat rules about asking questions, pacing, verification, recovery, local history, or ending a session. Include a project-specific consequence where useful, such as trying a single drum hit before building a kit because tracking latency may make it unplayable.

Aim for fewer than 2,500 words in the generated `AGENTS.md`, counting both shared and project instructions but excluding linked assets. The build warns at 2,500 words or more; this is a review target, not a build failure.

Keep the first playable or usable result, essential constraints, and common fixes in `owl.md`. Put lengthy recipes and platform-specific diagnostics in `assets/`, with relative links saying when to read them. Assets are included in participant ZIPs but are not appended to `AGENTS.md`. Preserve useful trial observations and uncertainty when moving detail; shortening must not discard evidence or add a requirement to read every asset at startup. Omit introductions that merely explain the heading, such as “This section contains troubleshooting advice.”
