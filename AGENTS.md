<!-- OPENSPEC:START -->
# OpenSpec Instructions

These instructions are for AI assistants working in this project.

Always open `@/openspec/AGENTS.md` when the request:
- Mentions planning or proposals (words like proposal, spec, change, plan)
- Introduces new capabilities, breaking changes, architecture shifts, or big performance/security work
- Sounds ambiguous and you need the authoritative spec before coding

Use `@/openspec/AGENTS.md` to learn:
- How to create and apply change proposals
- Spec format and conventions
- Project structure and guidelines

Keep this managed block so 'openspec update' can refresh the instructions.

<!-- OPENSPEC:END -->

# Repository Guidelines

## Project Structure & Module Organization
This repository is currently documentation-only.
- `README.md` holds the public project synopsis.
- `design.md` contains the detailed framework notes and research mapping.
- `LICENSE` is the project license.

If you add code later, keep source under a dedicated top-level directory (for example, `src/`) and tests under `tests/` to keep navigation obvious.

## Build, Test, and Development Commands
There are no build or runtime commands yet. If you introduce tooling, document it in `README.md` and update this file with exact commands (for example, `npm run build`, `pytest`, or `make test`) and what they do.

## Coding Style & Naming Conventions
For documentation, follow these conventions:
- Use Markdown headings in order (`#`, `##`, `###`) and keep sections short.
- Prefer sentence case in headings (e.g., "Project structure").
- Use ASCII unless the section is explicitly in Chinese.

For future code, add a formatter or linter and record the exact version and command in this guide.

## Testing Guidelines
No automated tests exist yet. If you add tests:
- Put them under `tests/`.
- Name files with a clear pattern like `test_<module>.py` or `<module>.spec.ts`.
- Include a single command to run all tests, plus any targeted patterns.

## Commit & Pull Request Guidelines
Git history only contains `Initial commit`, so there is no established convention yet. Use short, imperative commit messages (e.g., "Add evaluation glossary"). For pull requests:
- Provide a concise summary and list of changes.
- Link relevant issues or design discussions.
- Include screenshots or samples if you change documentation structure or diagrams.

## Security & Configuration Tips
Do not add credentials to this repository. If configuration files are added later, include `.example` templates and document required environment variables in `README.md`.
