# invinterface: Environment (Phase 0)

| | |
|---|---|
| Status | **Approved** (owner sign-off 2026-11-30) |
| Date | 2026-11-30 |
| Decision record | [ADR-0001](../adr/0001-dev-environment.md): native local first, dev container as fallback |

## Requirements

| ID | Requirement | Verified by |
|---|---|---|
| ENV-1 | Development and running happen natively on the owner's Windows ARM64 laptop. The dev container (`.devcontainer/`) is kept as the migration path to Codespaces or WSL2. | ADR-0001 |
| ENV-2 | The repo is cloned locally; git CLI (2.56, with Git Credential Manager) and GitHub Desktop are both available for commit/push. | Commit visible on GitHub |
| ENV-3 | Native ARM64 CPython ≥ 3.12 with a per-project virtual environment (`.venv`). | Spike prints `ARM64` |
| ENV-4 | Provisional core dependencies install from prebuilt wheels and import, and daily prices can be fetched. | `python scripts/spike_env.py` exits 0 |
| ENV-5 | First commit contains `.gitignore` (`.env`, `data/`, DB files, venv), `.env.example`, README; nothing sensitive. | Review the GitHub Desktop Changes list before the first commit |
| ENV-6 | CI runs the test suite on every push/PR (Linux x86_64). | GitHub Actions green |
| ENV-7 | README setup steps take a clean clone to a passing spike + test run. | Follow README in a fresh venv |

## Owner decisions

| ID | Decision | Status |
|---|---|---|
| D1 | Where real financial data may live | **Resolved:** on the owner's machine only, in git-ignored `data/` (NFR-3 unchanged) |
| D2 | Price source | **Resolved:** yfinance for MVP (spike passed natively), behind a swappable interface |

## Phase 0 checklist

- [x] D1 decided
- [x] Native ARM64 Python installed (3.13.17, 2026-11-30)
- [x] Phase 0 files in the clone, committed and pushed (dc8b660)
- [x] Virtual environment created, dependencies installed from prebuilt wheels only (ENV-3)
- [x] `python scripts/spike_env.py` passes (ENV-4) and D2 recorded
- [x] `pytest` passes locally (2 passed) and CI is green (ENV-6, run 46557841590)

### Spike result (2026-11-30)

```
[PASS] python: Python 3.13.17 on Windows ARM64
[PASS] numpy: numpy 2.5.5
[PASS] pandas: pandas 3.1.2
[PASS] price fetch: VTI 251 daily rows, 2025-12-01 to 2026-11-30, unadjusted Close + Dividends + Splits present
```

Note: Windows long-path support is off on this machine. Keep the repo and `.venv` at short paths (e.g. `Documents\GitHub\invinterface`).
- [x] **Gate:** owner sign-off → Phase 1 (high-level requirements), 2026-11-30

## Files in this phase

| File | Purpose |
|---|---|
| `.gitignore`, `.env.example` | Secrets and data never committed |
| `requirements-dev.txt` | **Provisional** spike dependencies; replaced in technical design |
| `scripts/spike_env.py` | ENV-4 check |
| `tests/test_smoke.py` | Placeholder test so CI runs |
| `.github/workflows/ci.yml` | CI on Linux |
| `.devcontainer/devcontainer.json` | Fallback environment (Codespaces / WSL2), not used day to day |
