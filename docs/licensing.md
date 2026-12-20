<!-- SPDX-FileCopyrightText: 2026 Łukasz Gieryk -->
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

# Licensing policy

## 1. Scope and intent

AMI's requirements for its own material are attribution and preservation of the applicable notices. Forks, modifications, and commercial reuse are permitted. There is no AMI-specific NonCommercial or ShareAlike requirement.

The defaults in [LICENSE.md](../LICENSE.md) are MIT for software and CC BY 4.0 for documentation, metadata, Owl instructions, and original creative assets. These defaults cover AMI's material, not third-party rights or material that is not subject to copyright. Copyright protects eligible expression, not the underlying idea of a project.

The copyright holder for original material contributed by the project owner is Łukasz Gieryk. Other contributors retain their rights and must receive their own attribution. A contributor's name or pseudonym may be used; an email address is optional. Do not replace an upstream author's notice with the AMI author's name.

## 2. License texts and file notices

Store each applicable license text once in the repository's root `LICENSES/`, named by its exact SPDX identifier, for example `MIT.txt` or `CC-BY-4.0.txt`. Preserve the text of the license. A license absent from the SPDX list requires an explicit reviewed identifier and its actual terms; an arbitrary website address is not a license.

Keep each file's attribution and license in the file itself or in an accompanying notice. For text files, use `SPDX-FileCopyrightText` and `SPDX-License-Identifier` comments. For files that cannot contain comments, use a sibling `<filename>.license` file, retaining the original extension, such as `preview.webp.license`. Record the original source for external material and describe modifications when applicable. Preview illustrations are covered even though they are not included in participant ZIPs. Record the authorship of descriptions and project-specific Owl guidance as well as assets.

Use the existing copyright information supplied with third-party work. Preserve additional attribution, disclaimer, or other notices that its terms require. A generic shared MIT text must not replace the differing copyright notices supplied by individual MIT projects. Keep required accompanying notices alongside the relevant material and include them in redistributions.

Keep one source for each file's attribution and license assignment. Generated attribution records are derived from file notices.

## 3. Third-party material

Before including a resource, establish its provenance, the right to redistribute it, and the conditions for the intended use and modifications. This applies to images, models, sounds, music, fonts, and bundled code. Public availability alone is not permission. If the necessary permission cannot be established, omit the material or obtain permission before publication.

Prefer resources that preserve commercial reuse and participant choice, such as appropriately licensed MIT code, CC BY artwork, and CC0 resources. They retain their actual terms; do not relabel them as AMI-owned work. Other licenses, including GPL, ShareAlike, NonCommercial, NoDerivatives, font-specific, or custom terms, require review before inclusion. If their obligations conflict with the intended use, select an alternative or obtain suitable permission. Merely putting separate files in one repository does not establish that every proposed combination is permitted.

Where a license requires an editable source or other accompanying material, include it or supply it in the way the license requires. An exported image or minified file must not be assumed to satisfy every source-distribution obligation.

## 4. Generated pages and packages

The build must read SPDX comments and accompanying `.license` files from the materials used for each generated output, including shared Owl instructions and project files. It must preserve file-specific notices and make project attribution and license information available from the website. Each participant ZIP must stand alone: include accompanying notices for bundled assets, the applicable license texts from `LICENSES/`, and a readable attribution record for the material actually included. It must not depend on a relative path to a license file outside the ZIP. Attribution records and license copies are generated from these sources.

Generated participant `README.md` and `AGENTS.md` files inherit the licenses and attribution of the AMI text they contain. Combining instructions must preserve attribution to their respective authors. Reference implementations from `ami-solutions` are not part of this distribution.

Generated participant `README.md`, `AGENTS.md`, and `ATTRIBUTION.md` omit SPDX comment headers. Their notices are collected in `ATTRIBUTION.md` instead, with one line per source material under the output file it contributes to: a full GitHub source link, the license link, and all supplied copyright notices. Preserve additional source and modification notices on that line. The localized attribution text uses the same notice as the locale file already listed among the README sources. This presentation change does not replace source-file notices, infer authorship, or introduce project metadata defaults. Multiple contributors retain their respective attribution.

License links in the readable credits point to the public AMI license pages, matching the website. Applicable full license texts are still bundled in the ZIP's `LICENSES/` directory, so the package remains self-contained offline. Required asset notices remain alongside their files.

Website credits group attribution by shared AMI material and project, including illustrations and assets. Group identical notices while preserving distinct authors, licenses, sources, and modification notes. File-level notices remain the source of these records.

AMI imposes no license on newly written participant code, music, or other work merely because AMI helped create it. Participants choose how to share their own work, subject to the actual terms of materials they reuse. Explain any relevant third-party obligations before introducing an asset or dependency with additional requirements.

## 5. Contributions and AI assistance

Submitting a contribution means offering the contributor's own material under the applicable AMI default license, unless a different license is explicitly identified and accepted. It does not transfer copyright to the AMI owner. Contributors must be entitled to grant that permission and must identify third-party material and its terms.

AI assistance does not remove these responsibilities. Describe relevant AI involvement in the contribution when needed to establish provenance; identify any supplied reference material and review the result for third-party content. Do not invent copyright holders or claim rights that cannot be established. Licensing statements apply only to rights that the licensor can grant.

## 6. References

1. [MIT license](https://spdx.org/licenses/MIT.html).
2. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
3. [REUSE specification](https://reuse.software/spec-3.3/) and [FAQ](https://reuse.software/faq/).
4. [WIPO copyright FAQ](https://www.wipo.int/en/web/copyright/faq-copyright).
