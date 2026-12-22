# PQC eBook AI Skills

A growing, beginner-to-expert skill library for planning and writing eBooks with AI-assisted workflows. Editing, design, production, publishing, marketing and automation are planned stages, not yet implemented skill packages.

> **Core principle:** AI accelerates the work; the author remains accountable for originality, accuracy, rights, quality, and the reader's experience.

## Install with one command

Requires **Node.js 22.20 or later** and the [Skills CLI](https://github.com/vercel-labs/skills).

Run this in your project directory to install all currently available eBook skills for your supported AI coding agents:

```bash
npx skills add parallelquintillioncoders/pqc-ebook-ai-skills --all
```

To install the skills globally across projects:

```bash
npx skills add parallelquintillioncoders/pqc-ebook-ai-skills --all --global
```

To preview the available skills before installing:

```bash
npx skills add parallelquintillioncoders/pqc-ebook-ai-skills --all --list
```

Verify the installed skills with:

```bash
npx skills list
```

**Current availability:** Foundation, Research & Planning, and Writing & Storytelling skills are installable. See [INSTALL.md](INSTALL.md) for the current inventory.

## What this repository covers

The intended eBook lifecycle (coverage is added progressively):

1. Learn eBook concepts, formats, terminology, and production basics.
2. Research readers, topics, demand, competing books, and credible sources.
3. Plan the promise, structure, chapters, learning outcomes, and editorial approach.
4. Draft fiction, nonfiction, children's, educational, and technical books.
5. Edit for structure, clarity, voice, consistency, accuracy, and correctness.
6. Create original illustrations, diagrams, covers, and coherent visual systems.
7. Design layouts and produce accessible EPUB, Kindle-compatible, and PDF files.
8. Check copyright, permissions, attribution, metadata, and distribution requirements.
9. Publish, promote, measure reader feedback, and improve future editions.
10. Automate repeatable stages with controlled AI agents and quality gates.

## Learning path

Follow the numbered stages in order. A beginner should not start by generating chapters or designing a cover.

| Stage | Folder | Outcome |
|---|---|---|
| 01 | `01-foundation/` | Understand books, eBooks, readers, formats, and basic workflows |
| 02 | `02-research-and-planning/` | Research readers, competitors, evidence, positioning, and book architecture |
| 03 | `03-writing-and-storytelling/` | Build outlines and draft a coherent manuscript |
| 04 | `04-editing-and-quality/` | Improve structure, language, evidence, and consistency |
| 05 | `05-illustration-and-design/` | Create original, consistent visual assets and layouts |
| 06 | `06-formatting-and-production/` | Produce and test EPUB, Kindle, and PDF deliverables |
| 07 | `07-publishing-and-distribution/` | Prepare rights, metadata, platforms, and releases |
| 08 | `08-marketing-and-monetisation/` | Position, launch, promote, and learn from sales |
| 09 | `09-advanced-ai-workflows/` | Coordinate agents, context, review, and provenance |
| 10 | `10-automation-and-quality-control/` | Automate repeatable work with tests and human approval |

## Repository layout

```text
.
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── ROADMAP.md
├── docs/
│   ├── ebook-lifecycle.md
│   ├── quality-gates.md
│   └── responsible-ai-and-rights.md
├── skills/
│   ├── 01-foundation/
│   ├── 02-research-and-planning/
│   ├── 03-writing-and-storytelling/
│   ├── 04-editing-and-quality/
│   ├── 05-illustration-and-design/
│   ├── 06-formatting-and-production/
│   ├── 07-publishing-and-distribution/
│   ├── 08-marketing-and-monetisation/
│   ├── 09-advanced-ai-workflows/
│   └── 10-automation-and-quality-control/
└── examples/
    ├── beginner-nonfiction/
    └── children's-picture-book/
```

Each skill is a self-contained instruction package. Read its `SKILL.md` first. Required templates and references are stored inside the skill folder so they travel with the installed skill.

## How to use a skill

1. Identify the task and its stage in the lifecycle.
2. Open the matching skill's `SKILL.md`.
3. Supply the requested inputs and source material.
4. Follow the workflow in sequence; do not skip its checks.
5. Save decisions and outputs in the project workspace.
6. Run the stated quality checks.
7. Get human approval for factual, editorial, rights, and publishing decisions.

## Research and planning

The second stage is now available: [Research and planning](skills/02-research-and-planning/README.md). It includes reader research, competitor analysis, source discovery, evidence management, positioning, book architecture, TOC design, and a writing handoff.

Reusable resources are bundled inside the relevant skill folders and linked from their `SKILL.md` files.

## Writing and storytelling

Stage 03 is now available: [Writing and Storytelling](skills/03-writing-and-storytelling/README.md). It combines book architecture and narrative craft through five installable skills:

- Book concept, big-idea validation and manuscript architecture.
- Story and plot development for fiction and story-led nonfiction.
- Evidence-led nonfiction book writing.
- Chapter drafting for fiction and nonfiction.
- Author voice, manuscript continuity and consistency.

Canonical writing templates (each stored inside its owning installable skill):
- [Book blueprint](skills/03-writing-and-storytelling/01-book-concept-and-architecture/templates/book-blueprint.md)
- [Chapter contract](skills/03-writing-and-storytelling/04-chapter-drafting/templates/chapter-contract.md)
- [Story bible](skills/03-writing-and-storytelling/02-story-and-plot-development/templates/story-bible.md)

## Beginner starting point

Start here:

- [What is an eBook?](skills/01-foundation/01-ebook-basics/SKILL.md)
- [Understand eBook formats](skills/01-foundation/02-ebook-formats/SKILL.md)
- [Choose a reader and book purpose](skills/01-foundation/03-reader-and-purpose/SKILL.md)
- [Choose and validate a topic](skills/01-foundation/04-topic-selection/SKILL.md)
- [Create your first book brief](skills/01-foundation/03-reader-and-purpose/templates/book-brief.md)

## Quality rules

- Never invent sources, quotations, research findings, credentials, or endorsements.
- Treat AI output as a draft, not automatically publishable material.
- Do not imitate a living author or reproduce copyrighted text, characters, or protected artwork.
- Track image, font, quotation, and source permissions.
- Do not promise sales, rankings, bestseller status, or platform acceptance.
- Validate the actual exported files on more than one reading environment where practical.
- Keep a human author/editor responsible for the final work.

See the repository-level [quality gates](docs/quality-gates.md) and [responsible AI and rights](docs/responsible-ai-and-rights.md). Installable skills also include the relevant guidance in their own folders.

## Scope

This repository provides educational workflows and reusable AI instructions. It is not legal, tax, medical, financial, or platform-specific professional advice. Platform rules, file specifications, prices, and legal requirements can change; verify current requirements before publication.

## Status

**Current release:** Foundation, Research & Planning, and Writing & Storytelling. Remaining lifecycle stages will be added in progressive, reviewed batches.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
