# ADR-0001: Native local development first, dev container as fallback

| | |
|---|---|
| Status | Accepted (2026-11-30); revisit if the ENV-4 spike fails |
| Date | 2026-11-30 |

## Context

The owner's laptop is a Surface Pro 11 (Snapdragon X Elite, Windows 11 ARM64). Compiled Python packages (numpy, pandas) have historically lagged on Windows ARM64. Options considered: native Windows ARM64, GitHub Codespaces (x86_64 Linux in the cloud), or the same dev container run locally in WSL2/Docker.

## Options

| | A. Native Windows ARM64 | B. GitHub Codespaces | C. Dev container locally (WSL2/Docker) |
|---|---|---|---|
| Arch | win_arm64 | x86_64 Linux | aarch64 Linux |
| Local installs | Python (git via GitHub Desktop) | None | WSL distro + Docker / Dev Containers |
| Real data location | Owner's machine | GitHub-hosted VM disk | Owner's machine |
| Main risk | Dependency wheels on win_arm64 | Price API throttling; data off-machine | Setup effort |

## Decision

Work **natively on the Surface (A)**, with real data kept on the machine. git operations go through GitHub Desktop.

Keep `.devcontainer/devcontainer.json` in the repo as a ready **migration path to Codespaces (B) or local containers (C)** if a native dependency fails. CI runs on Linux x86_64 regardless, which also catches anything platform-specific.

## Triggers to migrate

- A required dependency has no win_arm64 wheel and won't build from source cleanly.
- Tests pass in CI (Linux) but fail natively, or the reverse, for platform reasons.

## Consequences

- NFR-3 ("runs locally; only ticker symbols leave the machine") stands unchanged; open decision D1 is resolved.
- Every new dependency is checked for win_arm64 wheels before it's adopted (part of the technical design).
- Native ARM64 Python is required; x64 Python under emulation is not used.
