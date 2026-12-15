#!/usr/bin/env python3
"""Deterministic reconciliation checks for the synthetic SCR fixture.

This does not test OCR, PDF extraction, Registrato access, or a real report.
It validates only category separation, period totals, and arithmetic.
"""
from __future__ import annotations

import json
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "synthetic_scr_sample.json"
ALLOWED = {"debt_balance", "credit_limit", "co_obligation", "credit_to_release"}

def money(value: object) -> Decimal:
    return Decimal(str(value)).quantize(Decimal("0.01"))

def main() -> None:
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert data["fixture_type"] == "SYNTHETIC_TEST_DATA_NOT_A_REAL_SCR_REPORT"

    calculated = {}
    for period in data["periods"]:
        month = period["data_base"]
        totals = defaultdict(Decimal)
        for record in period["records"]:
            category = record["category"]
            assert category in ALLOWED, f"Unexpected category: {category}"
            amount = money(record["amount"])
            assert amount >= 0, "Negative amount requires explicit source semantics"
            totals[category] += amount
        calculated[month] = {k: money(v) for k, v in totals.items()}

    months = sorted(calculated)
    assert len(months) == 2, "Fixture expects exactly two comparable data-base months"
    for month in months:
        expected = data["expected"][month]
        for category in ALLOWED:
            actual = calculated[month].get(category, Decimal("0.00"))
            target = money(expected[category])
            assert actual == target, f"{month} {category}: {actual} != {target}"

    earlier, later = months
    old_debt = calculated[earlier]["debt_balance"]
    new_debt = calculated[later]["debt_balance"]
    delta = new_debt - old_debt
    assert delta == money(data["expected"]["debt_balance_change"])
    percent = (delta / old_debt * Decimal("100")).quantize(Decimal("0.01"))
    expected_percent = Decimal(str(data["expected"]["debt_balance_change_percent"])).quantize(Decimal("0.01"))
    assert percent == expected_percent, f"Debt change percentage {percent} != {expected_percent}"

    print("PASS: fixture is explicitly synthetic")
    print("PASS: debt balances are summed separately by data-base")
    print("PASS: limits, co-obligations, and credit-to-release remain separate")
    print(f"PASS: debt balance change {earlier} -> {later} = R$ {delta:.2f} ({percent}%)")
    print("LIMIT: no real SCR PDF/image extraction or Registrato behavior tested")

if __name__ == "__main__":
    main()
