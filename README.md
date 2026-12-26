# Python Backend Modules & Packages — Practice Pack

Five small FastAPI apps and one shared Python package, inspired by the example masterclass. The starter APIs work; your job is to complete the exercises. Each app has its own virtual environment, even though all five use the same editable shared package.

## What you will practice

- Python modules, packages, `__init__.py` and imports
- API routes, schemas, service functions and in-memory repositories
- Shared package installation, isolated environments and pytest
- HTTP calls between services and testing without external services

## Requirements and setup

Python 3.10 or newer and internet access to install dependencies. Extract the ZIP, then open a terminal at this folder. These commands create **five** virtual environments and install dependencies and the shared package into each one.

macOS/Linux:
```bash
chmod +x setup_unix.sh
./setup_unix.sh
```
Windows PowerShell:
```powershell
.\setup_windows.ps1
```
If script execution is blocked, use `Set-ExecutionPolicy -Scope Process Bypass` for the current PowerShell session and retry. You can instead set up one app at a time:
```bash
cd app2_calculator
python -m venv .venv
# macOS/Linux
.venv/bin/python -m pip install -r requirements.txt -e ../shared_package
# Windows PowerShell (use instead)
.venv\Scripts\python -m pip install -r requirements.txt -e ../shared_package
```

## Start the APIs

Open a separate terminal per app, starting at this root each time. For example:
```bash
cd app1_users
# macOS/Linux
.venv/bin/python -m uvicorn app.main:app --reload --port 8001
# Windows PowerShell (use instead)
.venv\Scripts\python -m uvicorn app.main:app --reload --port 8001
```

| App | Folder | Port | Docs |
| --- | --- | --- | --- |
| Users | `app1_users` | 8001 | http://127.0.0.1:8001/docs |
| Calculator | `app2_calculator` | 8002 | http://127.0.0.1:8002/docs |
| Products | `app3_products` | 8003 | http://127.0.0.1:8003/docs |
| Monitoring | `app4_monitoring` | 8004 | http://127.0.0.1:8004/docs |
| Gateway | `app5_gateway` | 8005 | http://127.0.0.1:8005/docs |

The apps use the same Python package name `app`; run commands from **one app folder at a time**, not from the project root. Data is held in memory and resets when a server restarts; `--reload` can also reset data. Start Users before trying the gateway's `/users-count` endpoint. Monitoring is simulated; it does not contact any machine.

## Test and learn

Run the starter tests from each app folder:
```bash
# macOS/Linux
.venv/bin/python -m pytest -q tests
# Windows PowerShell (use instead)
.venv\Scripts\python -m pytest -q tests
```
Start with `docs/LEARNING_PATH.md` and `docs/EXERCISES.md`. Each app has a `practice_checks.py` file. These are **intentionally failing challenge checks**, excluded from the default starter test run. After doing an exercise run, for example:
```bash
# from the appropriate app folder, macOS/Linux
.venv/bin/python -m pytest -q practice_checks.py
# on Windows replace .venv/bin/python with .venv\Scripts\python
```
You can run a single named check with `-k`, e.g. `-k power`. Write your own tests too: the supplied checks are examples, not a complete specification. Check `/docs` and try the endpoints manually. See `docs/LEARNING_PATH.md` for sample requests and a map of the files.

This is an educational starter, not production-ready: it has no persistence, authentication, or distributed state.
