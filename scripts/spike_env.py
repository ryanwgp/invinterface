"""Phase 0 environment spike (ENV-4).

Checks that the container's Python and the provisional core dependencies work,
and that daily prices can be fetched from where this runs (Codespaces IPs may
be throttled by Yahoo). Uses only public ticker data; touches no personal data.

Run:  python scripts/spike_env.py
Exit code 0 = all checks passed.
"""

from __future__ import annotations

import platform
import sys

TICKER = "VTI"
MIN_ROWS = 200  # ~1 trading year is ~252 rows


def check(name: str, fn) -> bool:
    try:
        detail = fn()
        print(f"[PASS] {name}: {detail}")
        return True
    except Exception as exc:  # noqa: BLE001 - spike reports every failure
        print(f"[FAIL] {name}: {type(exc).__name__}: {exc}")
        return False


def python_info() -> str:
    if sys.version_info < (3, 12):
        raise RuntimeError(f"need Python >= 3.12, got {platform.python_version()}")
    return f"Python {platform.python_version()} on {platform.system()} {platform.machine()}"


def import_numpy() -> str:
    import numpy as np

    return f"numpy {np.__version__}"


def import_pandas() -> str:
    import pandas as pd

    return f"pandas {pd.__version__}"


def fetch_prices() -> str:
    import yfinance as yf

    df = yf.Ticker(TICKER).history(period="1y", interval="1d", auto_adjust=False)
    if df.empty:
        raise RuntimeError("no rows returned (possible rate limit or block)")
    if len(df) < MIN_ROWS:
        raise RuntimeError(f"only {len(df)} rows, expected >= {MIN_ROWS}")
    missing = {"Close", "Dividends", "Stock Splits"} - set(df.columns)
    if missing:
        raise RuntimeError(f"missing columns: {sorted(missing)}")
    first, last = df.index[0].date(), df.index[-1].date()
    return f"{TICKER} {len(df)} daily rows, {first} to {last}, unadjusted Close + Dividends + Splits present"


def main() -> int:
    results = [
        check("python", python_info),
        check("numpy", import_numpy),
        check("pandas", import_pandas),
        check("price fetch", fetch_prices),
    ]
    ok = all(results)
    print("\nSPIKE PASSED" if ok else "\nSPIKE FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
