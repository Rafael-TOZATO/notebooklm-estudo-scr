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

    for month, expected in data["expected"].items():
        if month not in calculated:
            continue
        for category in ALLOWED:
            actual = calculated[month].get(category, Decimal("0.00"))
            target = money(expected[category])
            assert actual == target, f"{month} {category}: {actual} != {target}"

    months = sorted(calculated)
    assert len(months) == 2, "Fixture expects exactly two comparable data-base months"
    earlier, later = months
    old_debt = calculated[earlier]["debt_balance"]
    new_debt = calculated[later]["debt_balance"]
    delta = new_debt - old_debt
    expected_delta = money(data["expected"]["debt_balance_change"])
    assert delta == expected_delta, f"Debt delta {delta} != {expected_delta}"

    # The test explicitly prevents presenting a grand total that mixes categories.
    for month in months:
        assert set(calculated[month]).issubset(ALLOWED)
        assert calculated[month]["debt_balance"] != sum(calculated[month].values()) or (
            calculated[month]["credit_limit"] == 0
            and calculated[month]["co_obligation"] == 0
            and calculated[month]["credit_to_release"] == 0
        )

    print("PASS: fixture is explicitly synthetic")
    print("PASS: debt balances are summed separately by data-base")
    print("PASS: limits, co-obligations, and credit-to-release remain separate")
    print(f"PASS: debt balance change {earlier} -> {later} = R$ {delta:.2f}")
    print("LIMIT: no real SCR PDF/image extraction or Registrato behavior tested")

if __name__ == "__main__":
    main()
