# Development Agent Instructions

## Project Scope

These instructions apply to all work in this repository. The project modernizes
and maintains the public Grizzly Robotics documentation website.

## Required Branch and Git Rules

- Work only on `modernization-2027` unless the repository owner explicitly
  approves another branch.
- Do not modify or merge into the default branch.
- Preserve existing commits and attribution.
- Do not force-push or delete history.
- Do not publish or deploy changes without authorization.
- Do not change Windows execution policies or security settings.

## Content Rules

- Preserve existing documentation unless an approved replacement is available.
- Clearly label Draft, Under Review, Approved, and Archived material.
- Do not mark policy or safety documentation Approved without explicit
  authorization from the appropriate mentor or qualified reviewer.
- Do not invent team policies, safety procedures, equipment specifications,
  historical facts, or season information.
- Keep credentials, student information, assessment results, private forms,
  and invitation codes out of the public repository.
- Do not publish original PDFs or copyrighted external manuals without
  authorization.
- Keep historical procedures separate from current approved requirements.

## Repository Layout

- Documentation sources live in `docs/`.
- Sphinx configuration is `docs/conf.py`.
- Read the Docs configuration is `.readthedocs.yaml`.
- Python dependencies are pinned in `requirements.txt`.
- Static assets belong under `docs/_static/`.
- Templates belong under `docs/_templates/` or the Contributing template library.
- GitHub validation belongs in `.github/workflows/`.

## Python Environment

Use the existing Windows virtual environment directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m sphinx -E -W --keep-going -b html docs _build\html
```

Do not rely on a shell activation script.

## Before Editing

1. Inspect the relevant files and current Git status.
2. Explain the current state and likely risks.
3. Make only the approved, scoped changes.
4. Run strict Sphinx validation.
5. Review the resulting worktree.
6. Stop before unrelated phases unless explicitly approved.

## Validation

Before completing a documentation change, run:

```powershell
.\.venv\Scripts\python.exe -m sphinx -E -W --keep-going -b html docs _build\html
.\.venv\Scripts\python.exe -m sphinx -E -W --keep-going -b linkcheck docs _build\linkcheck
npx.cmd --yes prettier@3.6.2 --check "README.md" "docs/**/*.md"
```

Resolve navigation, broken-link, and warning errors rather than suppressing them
without review.

## Approval and Architectural Decisions

Ask for approval before major architectural decisions, new dependencies,
deployment changes, branding choices, policy publication, or phase transitions.
