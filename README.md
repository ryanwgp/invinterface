# invinterface

Personal portfolio performance tracker: time-weighted (TWR) and money-weighted (XIRR) returns across brokerage and retirement accounts, over any time window, with math that is tested and documented in this repo.

**Status:** Phase 0 (environment). Built spec-first: see [`docs/specs/`](docs/specs/).

## Setup (local Windows, primary)

Needs native **ARM64** Python 3.12+ on ARM devices (x64 Python elsewhere).

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
python scripts/spike_env.py
pytest
```

## Setup (fallback: Codespaces or dev container)

If a dependency won't install natively: on GitHub, **Code → Codespaces → Create codespace on main**, or open the folder in VS Code → **Reopen in Container**. Dependencies install automatically; then run the spike and `pytest`.

## Data and secrets

- Copy `.env.example` to `.env` for local settings. `.env` is git-ignored.
- Real exports and the database go in `data/` (git-ignored). **Never commit real financial data, account numbers, or credentials.**
- Test fixtures are synthetic.

## Docs

| | |
|---|---|
| [`HANDOFF.md`](HANDOFF.md) | Original project handoff (input to the specs) |
| [`docs/specs/00-environment.md`](docs/specs/00-environment.md) | Environment requirements and Phase 0 checklist |
| [`docs/specs/01-requirements.md`](docs/specs/01-requirements.md) | Requirements (MVP + slice backlog) |
| [`docs/adr/`](docs/adr/) | Architecture decision records |
