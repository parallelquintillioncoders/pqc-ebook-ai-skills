# Install PQC eBook AI Skills

## Requirements

- Node.js **22.20 or later**.
- The Skills CLI, invoked through `npx`.

## Install all available skills

Run this command from your project directory:

```bash
npx skills add parallelquintillioncoders/pqc-ebook-ai-skills --all
```

The `--all` option selects all skills found in this repository and all supported agents detected by the CLI. By default, installation is project-scoped.

## Install globally

To make the skills available across projects:

```bash
npx skills add parallelquintillioncoders/pqc-ebook-ai-skills --all --global
```

## Preview skills

```bash
npx skills add parallelquintillioncoders/pqc-ebook-ai-skills --all --list
```

## Verify

```bash
npx skills list
```

## Current skill inventory

There are currently 17 `SKILL.md` files available for installation:

- Foundation: eBook basics, formats, reader and purpose, topic selection.
- Research & Planning: reader research, market and competitor analysis, source discovery, evidence and citation management, book positioning, book architecture, table-of-contents design, research synthesis.
- Writing & Storytelling: book concept and architecture, story and plot development, nonfiction book writing, chapter drafting, voice and continuity.

Other lifecycle stages described in the README are planned or in progress and are not yet installable skill packages.

## References

- [Skills CLI repository and documentation](https://github.com/vercel-labs/skills)
