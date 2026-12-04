# Insurance Knowledge Assistant

A Python project being developed as an insurance knowledge assistant. The current
codebase is an initial scaffold: it contains validated application configuration,
but does not yet include document ingestion, search, or an AI question-answering
workflow.

## Current functionality

The `genai_day1.config` module provides:

- An immutable `Settings` data class with an application name and environment.
- `load_settings()`, which reads `APP_NAME` and `APP_ENV` from `.env` when
  present, or falls back to `.env.example`. Values already set in the process
  environment take precedence.
- Defaults of `insurance-knowledge-assistant` and `local`.
- Validation that the application name is not blank and that the environment is
  one of `local`, `test`, `staging`, or `production`.
- A command-line example that prints the loaded settings.

## Requirements

- Python 3.10 or newer
- Git (optional, for version control and GitHub)

## Develop from scratch

### 1. Get the project

To work from the existing GitHub repository:

```powershell
git clone https://github.com/Moupali/genai-day1.git
Set-Location .\genai-day1
```

Or, if you already have this project folder, open PowerShell in that folder and
continue with the next steps.

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow scripts for the current PowerShell
process, then activate the environment:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

The requirements file includes `python-dotenv`, which `load_settings()` uses to
load the project's environment file automatically.

### 4. Configure the application

You can use `.env.example` directly during development. For local settings that
should not be committed, copy it to `.env`:

```powershell
Copy-Item .env.example .env
```

Edit the file you choose as needed. `.env` takes precedence over `.env.example`
when both exist. The example currently contains:

```dotenv
APP_NAME=claim-assistant
APP_ENV=local
```

The `.env` file is ignored by Git. You can also set variables in the current
PowerShell session; those values override matching entries in either file:

```powershell
$env:APP_NAME = "insurance-knowledge-assistant"
$env:APP_ENV = "local"
```

### 5. Run the current configuration example

From the project root:

```powershell
python .\src\genai_day1\config.py
```

Expected output:

```text
Application: claim-assistant
Environment: local
```

### 6. Make and verify changes

The project uses a `src` layout. To import the package from an interactive
Python session or a future test suite without installing the project as a
package, set the source directory on `PYTHONPATH`:

```powershell
$env:PYTHONPATH = "$PWD\src"
python -c "from genai_day1.config import load_settings; print(load_settings())"
```

There is not yet a test suite or test-runner configuration in the repository.
When adding functionality, add focused tests (for example with `pytest`) and
document the test command here.

## Project layout

```text
.
|-- .env.example
|-- .gitignore
|-- README.md
|-- requirements.txt
`-- src/
    `-- genai_day1/
        `-- config.py
```

## Push changes to GitHub

Review the changes before committing:

```powershell
git status
git add README.md
git commit -m "Add project development guide"
git push
```

If this is the first push for the current branch, use:

```powershell
git push -u origin main
```
