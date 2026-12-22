#!/usr/bin/env python3
"""Gate already researched legal bank classifications; never infer licences from names."""
import argparse
import json
import sys

IN_SCOPE = {"thai_commercial_bank", "thai_virtual_bank"}
EXCLUDED = {"foreign_bank_branch", "specialized_state_financial_institution", "other"}


def filter_institutions(records):
    if not isinstance(records, list):
        raise ValueError("expected a list of institution records")
    result = {"in_scope": [], "excluded": [], "unresolved": []}
    for row in records:
        if not isinstance(row, dict):
            raise ValueError("expected institution record objects")
        name = row.get("legal_name")
        category = row.get("category")
        source = row.get("source_url")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("legal_name must be a nonempty string")
        if not (
            row.get("verified") is True and isinstance(source, str) and source.strip()
            and isinstance(category, str)
        ):
            bucket = "unresolved"
        elif category in IN_SCOPE:
            bucket = "in_scope"
        elif category in EXCLUDED:
            bucket = "excluded"
        else:
            bucket = "unresolved"
        result[bucket].append(row)
    return result


def self_test():
    # Synthetic classifications, not live licensing claims.
    names_categories = [
        ("Local commercial", "thai_commercial_bank", True),
        ("Foreign-owned locally incorporated subsidiary", "thai_commercial_bank", True),
        ("Local virtual bank not yet launched", "thai_virtual_bank", True),
        ("Foreign bank Bangkok branch", "foreign_bank_branch", True),
        ("Specialized government bank", "specialized_state_financial_institution", True),
        ("Finance company", "other", True),
        ("Unverified local-sounding brand", "thai_commercial_bank", False),
        ("Unknown licence", "unknown", True),
        ("Unexpected category", "local", True),
    ]
    records = [
        {"legal_name": n, "category": c, "verified": v, "source_url": "synthetic"}
        for n, c, v in names_categories
    ]
    records.append({"legal_name": "No evidence", "category": "thai_commercial_bank", "verified": True})
    out = filter_institutions(records)
    assert out["in_scope"] == records[:3]
    assert out["excluded"] == records[3:6]
    assert out["unresolved"] == records[6:]
    assert sum(len(v) for v in out.values()) == len(records)
    assert filter_institutions([]) == {"in_scope": [], "excluded": [], "unresolved": []}
    print("PASS: domestic/virtual banks, foreign branches, state/nonbank exclusions, unverified categories")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
    else:
        try:
            print(json.dumps(filter_institutions(json.load(sys.stdin)), ensure_ascii=False, indent=2))
        except (ValueError, TypeError) as exc:
            parser.error(str(exc))
