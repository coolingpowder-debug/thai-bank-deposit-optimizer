#!/usr/bin/env python3
"""Estimate non-compounding interest on verified disjoint interest tranches.

Input via stdin: {"segments":[{"principal":10000,"rate_pct":3,"days":365,
"year_days":365,"tax_pct":0}, ...], "fees":0}. Segment principals are
interest exposures, not necessarily distinct deposits; never sum them for
maturity principal. No inferred tax, rate, eligibility or compounding.
"""
import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP


def decimal(value):
    if isinstance(value, bool):
        raise ValueError("boolean not numeric")
    d = Decimal(str(value))
    if not d.is_finite() or d < 0:
        raise ValueError("nonnegative finite numeric input required")
    return d


def calculate(data):
    periods = data["segments"]
    if not isinstance(periods, list) or not periods:
        raise ValueError("at least one segment needed")
    gross = tax = Decimal(0)
    details = []
    for row in periods:
        p, rate, days, basis, t = (decimal(row[k]) for k in (
            "principal", "rate_pct", "days", "year_days", "tax_pct"))
        if basis <= 0 or t > 100:
            raise ValueError("year_days must be positive and tax_pct 0–100")
        if days != days.to_integral_value():
            raise ValueError("days must be an integer")
        interest = p * rate / 100 * days / basis
        withholding = interest * t / 100
        gross += interest
        tax += withholding
        details.append({"gross": money(interest), "withholding": money(withholding),
                        "net_before_fees": money(interest - withholding)})
    fee = decimal(data.get("fees", 0))
    return {"gross_interest": money(gross), "estimated_withholding": money(tax),
            "fees": money(fee), "net_interest": money(gross - tax - fee),
            "segments": details,
            "limitation": "Simple non-compounding estimate; totals rounded at end. Use bank-specific rounding/compounding and never double-count overlapping exposures."}


def money(a):
    return str(a.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def self_test():
    rows = [{"principal": 10000, "rate_pct": 3, "days": 365, "year_days": 365, "tax_pct": 15},
            {"principal": 90000, "rate_pct": .8, "days": 365, "year_days": 365, "tax_pct": 15}]
    out = calculate({"segments": rows})
    assert out["gross_interest"] == "1020.00"
    assert out["estimated_withholding"] == "153.00"
    assert out["net_interest"] == "867.00"
    out = calculate({"segments": [{"principal": 100000, "rate_pct": 1.2, "days": 183, "year_days": 365, "tax_pct": 15}]})
    assert out["gross_interest"] == "601.64" and out["net_interest"] == "511.40"
    try:
        calculate({"segments": [{"principal": 100, "rate_pct": 1.2, "days": 1, "year_days": 0, "tax_pct": 15}]})
    except ValueError:
        pass
    else:
        raise AssertionError("zero day basis must fail")
    print("PASS: tranche calculation, tax, date-based term, invalid basis")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
    else:
        try:
            print(json.dumps(calculate(json.load(sys.stdin)), ensure_ascii=False, indent=2))
        except (ValueError, KeyError, TypeError, ArithmeticError) as e:
            ap.error(str(e))
