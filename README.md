# Grizzly-Docs

Grizzly Robotics programming and electronics documentation.

Source: https://github.com/YCSRobotics/grizzly-docs

Published site: https://grizzly-docs.readthedocs.io/en/latest/

## Local build

The project uses Python 3.12. Create the virtual environment from a PowerShell prompt:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Build the documentation:

```powershell
.\.venv\Scripts\python.exe -m sphinx -W --keep-going -b html docs _build\html
```

The generated website is in `_build\html\index.html`.

Do not run or modify team safety documentation until it has been reviewed and approved.

## Maintenance

- Read [CONTRIBUTING.md](CONTRIBUTING.md) before creating or changing documentation.
- Persistent development instructions are in [AGENTS.md](AGENTS.md).
- Project changes are summarized in [CHANGELOG.md](CHANGELOG.md).
