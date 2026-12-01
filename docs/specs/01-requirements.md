# invinterface: Requirements

| | |
|---|---|
| Status | DRAFT v0.2 for review: MVP-first rewrite |
| Date | 2026-11-30 |
| Source | HANDOFF.md (2026-11-29), owner review 2026-11-30 |
| Process | Requirements (this doc, approve first) → Functional design → Technical design → Tasks. Each later slice gets its own short requirements addendum when it's picked up. |

---

## 0. How this doc is organised

1. **Environment**: what the build runs on (settled first, because it can invalidate stack choices)
2. **Assumptions audit**: every assumption the handoff made, with a verdict
3. **MVP requirements**: the smallest thing that proves the core value
4. **Slice backlog**: everything else, as independent increments, ordered but not specified in detail
5. **Open questions**: only those that block the MVP

IDs: `ENV-n`, `MVP-n`, `NFR-n`, `SL-n` (slice). Acceptance criteria use *When / If … the system shall …*.

---

## 1. Environment

### 1.1 Current machine (checked 2026-11-30)

| Item | State |
|---|---|
| Device | Surface Pro 11, Snapdragon X Elite (X1E80100), Windows 11 ARM64 |
| Python | **Not installed** (only the Microsoft Store alias stub) |
| git | **Not installed** |
| GitHub CLI | **Not installed** |
| winget | Installed (v1.29) |
| VS Code | Installed |
| WSL | Binary present; distro not checked |
| Repo | Created on GitHub (private), not cloned locally |

### 1.2 Environment requirements

| ID | Requirement | Verified by |
|---|---|---|
| ENV-1 | Development and running happen natively on Windows ARM64. WSL is the fallback only if a required dependency won't install natively. | ENV-4 spike |
| ENV-2 | git and the GitHub CLI are installed and authenticated; the repo is cloned locally. | `git status` in the clone |
| ENV-3 | A native ARM64 CPython (current stable 3.x) is installed, with a per-project virtual environment. | `python -c "import platform; print(platform.machine())"` → `ARM64` |
| ENV-4 | **Dependency spike:** the planned core dependencies install from prebuilt ARM64 wheels and import cleanly *before* the stack is committed in the technical design. | Spike script passes |
| ENV-5 | The repo's first commit contains `.gitignore` (covering `.env`, `data/`, virtualenv), `.env.example`, and a README, and nothing else sensitive. | Review first commit |
| ENV-6 | One documented setup sequence takes a fresh machine to a passing test run. | README followed on a clean venv |

---

## 2. Assumptions audit (from the handoff)

Verdicts: **Keep**: carried into MVP as-is. **Keep, verify**: carried in, but checked by a spike. **Defer**: valid, moved to a slice. **Drop**: not needed. **Move**: belongs in a later spec phase, not requirements.

| # | Handoff assumption | Verdict | Note |
|---|---|---|---|
| A1 | Python | Keep, verify | ENV-4 spike on ARM64 |
| A2 | SQLite storage | Keep | Fits single-user local; no server |
| A3 | Private GitHub repo | Keep | Done |
| A4 | CSV history first, don't block on an API | Keep | Confirmed: Vanguard gives full transaction export |
| A5 | Plaid / SnapTrade for live data | Defer → SL-8 | Owner: **maintenance (keeping data current) is the real problem**, not history. This is the case for an API slice; evaluate it on that basis. |
| A6 | Vanguard, Guideline, Acorns all in scope | Keep for product; **MVP = Vanguard only** | Owner confident Guideline/Acorns workarounds exist → SL-1, SL-2 |
| A7 | Both TWR and XIRR | Keep | Core value |
| A8 | TWR daily-linked, split on external flows | Keep | Standard method |
| A9 | Time windows 1M, 3M, YTD, 1Y, since inception, custom | Keep | All cheap once the engine exists |
| A10 | Per-account and rolled-up views | Keep | |
| A11 | Custom groupings (core vs thematic) | Defer → SL-4 | |
| A12 | Benchmark overlay (SPY/VTI) | Defer → SL-5 | |
| A13 | yfinance for prices | Keep, verify | Unofficial; acceptable for MVP behind a swappable interface |
| A14 | Dashboard (Streamlit / web app / Ghostfolio) | Move → technical design; **MVP needs only a minimal view** | Ghostfolio conflicts with "own the math" goal; likely drop |
| A15 | Data model sketch (6 tables) | Move → technical design | Premature in requirements |
| A16 | 8-step build order | Drop | Replaced by MVP + slices |
| A17 | Render hosting / nightly cron | Defer → SL-9 | MVP runs locally, on demand |
| A18 | Acorns cost basis missing is a problem | Drop (for returns) | TWR and XIRR don't use cost basis. Only matters for a future gain/loss-by-lot view |
| A19 | Dividend treatment is an open decision | Defer → SL-3 (edge-case rules) | MVP uses one simple documented rule (MVP-9) |
| A20 | Methodology documented in repo | Keep | Scaled to MVP: one page |
| A21 | Unit tests on return math before real data | Keep | |
| A22 | Last-4 account masks, secrets in `.env`, `data/` ignored | Keep | |
| A23 | Need history reconstruction / opening positions | Defer → SL-3 | Not needed if Vanguard export reaches inception |

---

## 3. MVP

### 3.1 MVP goal

> **For my Vanguard accounts, show TWR and XIRR per account and combined, for any of the standard time windows, from my own full transaction export and public daily prices, with math I've tested and can read.**

If this works and the numbers look right against Vanguard's own reported figures, the core idea is proven and every slice is additive.

### 3.2 In / out

| In MVP | Not in MVP (see slices) |
|---|---|
| Vanguard: 2 taxable, Roth IRA, Traditional IRA | Guideline, Acorns |
| Full history from one Vanguard export | Incremental/maintenance updates, APIs |
| TWR + XIRR, per account and all-accounts | Groups, benchmarks |
| Presets + custom range | Charts beyond the simplest |
| Local, on-demand run | Scheduling, hosting |
| Simple flow rule (MVP-9) | Transfers between accounts, edge-case rules, reconciliation |

### 3.3 MVP functional requirements

| ID | Requirement |
|---|---|
| MVP-1 | The system shall import a Vanguard transaction history export into a local store. |
| MVP-2 | The system shall store accounts with a display name, type, and last-4 mask only. |
| MVP-3 | Re-importing the same export shall not create duplicates. |
| MVP-4 | The system shall fetch and cache daily closing prices for every security in the imported history. |
| MVP-5 | The system shall compute each account's end-of-day value for every day from its first transaction to the latest price date. |
| MVP-6 | The system shall compute TWR for a selected account, or all accounts combined, over a selected range. |
| MVP-7 | The system shall compute XIRR for the same selection and range. |
| MVP-8 | Ranges: 1M, 3M, YTD, 1Y, Since inception, Custom. Ranges over one year show annualised figures, labelled as such. |
| MVP-9 | **Flow rule (MVP):** contributions and withdrawals are external flows; everything else (buys, sells, dividends, reinvestment, fees, interest) is internal. Transfers between accounts are treated as external at the account level. Refinements → SL-3. |
| MVP-10 | A minimal view (form decided in technical design) shall show, for the chosen range: value, TWR, and XIRR for each account and the total, plus the data-as-of date. |
| MVP-11 | A one-page methodology note in the repo shall define the TWR and XIRR calculations used, with the test examples. |

### 3.4 MVP acceptance criteria

- **AC-1** *When* the same Vanguard export is imported twice, the stored transaction count shall be unchanged.
- **AC-2** *If* an export row can't be parsed, *then* the import shall stop, change nothing, and report the row and reason.
- **AC-3** TWR and XIRR functions shall pass unit tests against at least these hand-calculated cases, to within 0.01 percentage points, before running on real data:
  - single deposit, no further flows (TWR = XIRR period return)
  - large contribution just before a fall (TWR > money-weighted)
  - withdrawal mid-period
- **AC-4** *When* XIRR has no valid solution, the view shall show "n/a", not a number.
- **AC-5** **Sanity check:** for at least one account and one range, MVP TWR is within a tolerance the owner accepts of the return Vanguard reports for the same account and period. (Tolerance agreed at test time; differences are explained, not hidden.)
- **AC-6** The full pipeline (import → prices → values → returns) runs with one command.

### 3.5 Non-functional requirements (apply from MVP onward)

| ID | Requirement |
|---|---|
| NFR-1 | Private repo. **Never commit high-risk secrets:** passwords, API keys/tokens, SSNs/tax IDs, or full account numbers. Other financial data (balances, transactions, holdings) is acceptable in the private repo when useful. (Owner decision 2026-11-30.) |
| NFR-2 | Test fixtures may be synthetic or derived from real exports, provided they contain no NFR-1 high-risk items. |
| NFR-3 | Runs locally; only ticker symbols leave the machine. |
| NFR-4 | Return math is independent of UI and import code, so it can be tested alone. |
| NFR-5 | Importer and price source sit behind interfaces so adding an institution or swapping a price source doesn't touch the returns code. |
| NFR-6 | Same inputs produce the same outputs. |

---

## 4. Slice backlog (post-MVP)

Each slice is independently shippable and gets a short requirements addendum + design delta when picked up. Order is a proposal.

| Slice | Title | Value | Depends on |
|---|---|---|---|
| SL-1 | Guideline 401(k) importer | Coverage | MVP |
| SL-2 | Acorns importer (format TBD) | Coverage | MVP |
| SL-3 | Flow & transaction refinement: transfers between accounts, dividend/fee edge cases, opening positions, splits, gap handling. **Worked one problem at a time.** | Accuracy | MVP |
| SL-4 | Custom groupings (security and account groups) | Insight | MVP |
| SL-5 | Benchmark comparison (VTI/SPY) | Insight | MVP |
| SL-6 | Dashboard: charts, filters, holdings view | Usability | MVP |
| SL-7 | Data-quality report (missing prices, negative positions, drift) | Trust | SL-3 |
| SL-8 | **Maintenance:** keeping data current with minimum effort: incremental imports and/or aggregator API (Plaid vs SnapTrade evaluation), snapshot reconciliation | Low upkeep | MVP; informs SL-9 |
| SL-9 | Scheduling / hosting decision (local task vs Render) | Low upkeep | SL-8 |
| SL-10 | Methodology doc expanded with full edge-case examples; CSV export of numbers behind any figure | Trust | SL-3 |

Note: SL-8 may deserve to move up right after SL-1/SL-2, since upkeep is the identified long-term pain.

---

## 5. Open questions blocking MVP

| ID | Question | Needed by |
|---|---|---|
| OQ-1 | Can one Vanguard export cover all four accounts and their full history, and what columns does it include? (Owner provides a **redacted sample row set** to design the importer; nothing real committed.) | Functional design |
| OQ-2 | Does Vanguard hold any non-ticker positions (e.g. settlement money market only, or other funds without public prices)? | Functional design |
| OQ-3 | MVP view: is a terminal table acceptable for MVP, with the dashboard in SL-6, or is a minimal browser page required from day one? | Technical design |
| OQ-4 | Which Vanguard-reported figure do we compare to for AC-5 (Vanguard's personal performance page)? | MVP test |

---

## 6. Review checklist for the owner

- [ ] Environment section accurate; OK to install git, GitHub CLI, ARM64 Python via winget
- [ ] Assumptions audit verdicts agreed
- [ ] MVP scope = Vanguard only, TWR + XIRR, simple flow rule
- [ ] Slice list and order roughly right (especially where SL-8 maintenance sits)
- [ ] Open questions OQ-1 to OQ-4 answered or assigned
