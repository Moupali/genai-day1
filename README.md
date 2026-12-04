# Insurance Knowledge Assistant

A Python project being developed as an insurance knowledge assistant. The current
codebase is an initial scaffold: it contains validated application configuration,
but does not yet include document ingestion, search, or an AI question-answering
workflow.

## Current functionality

The `genai_day1.config` module provides:

- An immutable `Settings` data class with an application name and environment.
- `load_settings()`, which reads `APP_NAME` and `APP_ENV` from the process
  environment.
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

The current requirements file includes `python-dotenv`. The settings module
currently reads process environment variables directly; it does not yet load a
`.env` file automatically.

### 4. Configure the application

Copy the example file to a local `.env` file:

```powershell
Copy-Item .env.example .env
```

Edit `.env` as needed. Its current values are:

```dotenv
APP_NAME=insurance-knowledge-assistant
APP_ENV=local
```

The `.env` file is ignored by Git. Until `.env` loading is implemented, set
these variables in the current PowerShell session to apply custom values:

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
Application: insurance-knowledge-assistant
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
