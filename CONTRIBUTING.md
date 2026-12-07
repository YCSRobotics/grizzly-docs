# Contributing to Grizzly-Docs

This guide explains how students and mentors can contribute documentation.

## Clone the Repository

```powershell
git clone https://github.com/YCSRobotics/grizzly-docs.git
cd grizzly-docs
git switch modernization-2027
```

If another branch is explicitly assigned for your work, use that branch instead.

## Create a Virtual Environment

Python 3.12 is the supported version.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

PowerShell execution policy does not need to be changed.

## Build the Website

```powershell
.\.venv\Scripts\python.exe -m sphinx -E -W --keep-going -b html docs _build\html
```

The strict warning-as-error option helps catch broken navigation and formatting
problems.

## Preview the Website Locally

After building:

```powershell
py -m http.server 8000 --directory _build\html
```

Open `http://localhost:8000/`.

Stop the preview server with `Ctrl+C`.

## Create a Documentation Page

1. Choose an existing folder under `docs/` that matches the subject.
2. Copy the closest template from `docs/contributing/templates/`.
3. Use reStructuredText (`.rst`) or Markdown (`.md`).
4. Add title, purpose, scope, owner, approval status, date, version,
   requirements, responsibilities, sources, and revision history.
5. Mark the page `Draft` until authorized review is complete.
6. Do not add private student information or credentials.

## Update Navigation

Add a new page to the closest `index.rst` or `index.md` with a `toctree`
directive. Every page should be reachable from navigation.

Keep the permanent handbook separate from season-specific documentation.

## Run Quality Checks

```powershell
.\.venv\Scripts\python.exe -m sphinx -E -W --keep-going -b html docs _build\html
.\.venv\Scripts\python.exe -m sphinx -E -W --keep-going -b linkcheck docs _build\linkcheck
npx.cmd --yes prettier@3.6.2 --check "*.md" "docs/**/*.md"
```

Markdown formatting is also checked automatically for pull requests.

## Review and Approval

Every policy and safety page requires review by the appropriate mentor or
qualified team representative.

Use these statuses:

- `Draft`: not reviewed or approved
- `Under Review`: available for authorized review
- `Approved`: authorized for publication
- `Archived`: retained for reference, not current guidance

Do not mark safety or policy content Approved on your own.

## Archive Outdated Documentation

1. Change the page status to `Archived`.
2. Add an explanation of why it is no longer current.
3. Link to a current approved replacement if available.
4. Preserve source attribution and revision history.
5. Remove it from current navigation or place it under Historical Archives.

## Add a Future Season

Create a new folder under `docs/seasons/`, for example `docs/seasons/2028/`.
Add an index and link it from `docs/seasons/index.rst`. Keep only approved,
season-specific information in that folder.

## Submit a Pull Request

1. Create a focused branch.
2. Make the smallest complete change.
3. Run all local checks.
4. Open a pull request on GitHub.
5. Complete the pull request template.
6. Wait for the requested technical and documentation review.
7. Do not enable automatic deployment or change Read the Docs settings.
