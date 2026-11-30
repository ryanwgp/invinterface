# Portfolio Performance Tracker: Handoff

Personal tool to track investment performance across all of my brokerage and retirement accounts, with returns I can check over any time window. Built for control over the return math and for the fun of building it. Off-the-shelf options (Empower) exist; this is deliberately custom.

## Goals

- One view of performance across every investment account, per account and rolled up
- Selectable time windows (1M, 3M, YTD, 1Y, since inception, custom range)
- Two return measures, both visible:
  - **Time-weighted return (TWR):** how the holdings performed, ignoring when I added money
  - **Money-weighted return (XIRR):** my actual experience, including contribution timing
- Custom groupings beyond accounts (e.g. core index funds vs. thematic/individual stock positions)
- Methodology I can read and trust, documented in the repo

## Accounts in scope

| Institution | Accounts | Notes |
|---|---|---|
| Vanguard | 2 taxable brokerage, Roth IRA, Traditional IRA | Main holdings |
| Guideline | 401(k) | |
| Acorns | Investing account, Roth IRA | Does not report cost basis via Plaid |

Bank/card accounts (Chase, Amex, Ally, SoFi) are out of scope.

## Known constraints (found 2026-11-29)

- Plaid supports up to 24 months of investment transactions, but my linked accounts only returned **this month's** transactions. History cannot be reconstructed from Plaid alone.
- Plaid holdings give current snapshot only (quantity, value, cost basis), no past values.
- Plaid production access is gated and the Investments product is paid. Verify current personal-use terms before building around it. SnapTrade is the alternative to evaluate.
- Acorns cost basis is missing, so gain/loss for Acorns needs another source or gets excluded.

## Suggested build order

The key reorder: **don't block on Plaid.** CSV history plus public prices gets a working returns engine before any API approval.

1. **Repo scaffold.** Python, SQLite, private GitHub repo. `.env` for secrets, `data/` gitignored.
2. **CSV importers.** Parse transaction history exports from Vanguard, Guideline, and Acorns into one normalized `transactions` table (date, account, ticker, type, quantity, price, amount).
3. **Price history.** Daily closes per ticker (yfinance to start; swap later if it's unreliable). Cache in `prices` table.
4. **Position + valuation rebuild.** Replay transactions to get daily holdings per account, value them with prices, write `daily_values`.
5. **Returns engine.** TWR (daily-linked, splitting on external cash flows) and XIRR, for any account set and date range. Unit tests against hand-checked examples.
6. **Simple dashboard.** Date-range picker, account/group filter, return lines, benchmark overlay (SPY/VTI).
7. **Live feed.** Plaid or SnapTrade nightly holdings snapshot, reconciled against the rebuilt positions to catch drift.
8. **Scheduling.** Nightly job (Render cron is already familiar from the Smart DCA project).

## Data model sketch

- `accounts` (id, institution, type, tax_treatment, group_tags)
- `securities` (ticker, name, asset_class, custom_group)
- `transactions` (date, account_id, ticker, type, quantity, price, amount, fees, source)
- `prices` (ticker, date, close)
- `daily_values` (date, account_id, market_value, net_external_flow)
- `snapshots` (date, account_id, ticker, quantity, value, cost_basis, source) for live API pulls

## Open decisions

- Plaid vs. SnapTrade vs. CSV-only for v1
- Front end: Streamlit (fast) vs. small web app vs. Ghostfolio as a base (open source, self-hosted, worth a look before building the UI)
- Where it runs: local only vs. Render
- How to treat dividends (reinvested vs. cash) in TWR

## Security rules

- Private repo. Never commit API keys, access tokens, account numbers, or exported statements.
- Secrets in `.env` only; `.env` and `data/` in `.gitignore` from the first commit.
- Store last-4 masks for account identification, never full numbers.

## Environment notes

- If working on the Surface Pro 11 (Snapdragon, ARM64 Windows): use native ARM64 Python and check that compiled dependencies (pandas, numpy, scipy) install cleanly before committing to a stack. Fall back to WSL or another machine if wheels are missing.

## First session ask

1. Create the repo structure, `.gitignore`, `.env.example`, `pyproject.toml`, and a README.
2. Set up the SQLite schema above with a migration script.
3. Stub the CSV importer interface with one implementation (Vanguard first) and a test fixture.
4. Write the TWR and XIRR functions with unit tests before anything touches real data.
