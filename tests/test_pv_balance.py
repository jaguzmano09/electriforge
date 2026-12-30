"""Analytical references defined in PV_BALANCE_SPEC_001 before execution."""

import unittest
from decimal import Decimal
from itertools import product

from electriforge.application.pv_balance import Interval, calculate_balance


def interval(
    demand: str,
    generation: str,
    start: str = "2026-01-01T00:00:00+00:00",
    end: str = "2026-01-01T01:00:00+00:00",
) -> Interval:
    return Interval(start, end, demand, generation)


class TestBalance(unittest.TestCase):
    def test_reference_cases(self) -> None:
        for d, g, used, imp, exp, cover, ratio in [
            ("3", "1", "1", "2", "0", "0.33333333", "1.00000000"),
            ("1", "3", "1", "0", "2", "1.00000000", "0.33333333"),
            ("0", "0", "0", "0", "0", None, None),
        ]:
            with self.subTest(d=d, g=g):
                totals = calculate_balance([interval(d, g)], "UTC")["totals"]
                self.assertEqual(totals["self_consumption_kwh"], used)
                self.assertEqual(totals["import_kwh"], imp)
                self.assertEqual(totals["export_kwh"], exp)
                self.assertEqual(totals["demand_coverage_ratio"], cover)
                self.assertEqual(totals["self_consumption_ratio"], ratio)

    def test_multiperiod(self) -> None:
        items = [
            interval("2", "3"),
            interval("4", "1", "2026-01-01T01:00:00+00:00", "2026-01-01T02:00:00+00:00"),
        ]
        result = calculate_balance(items, "UTC")["totals"]
        self.assertEqual(
            (result["self_consumption_kwh"], result["import_kwh"], result["export_kwh"]),
            ("3", "3", "1"),
        )
        self.assertEqual(
            (result["demand_coverage_ratio"], result["self_consumption_ratio"]),
            ("0.50000000", "0.75000000"),
        )

    def test_conservation(self) -> None:
        for demand, generation in product(range(8), repeat=2):
            row = calculate_balance([interval(str(demand), str(generation))], "UTC")["intervals"][0]
            self.assertEqual(
                Decimal(row["generation_kwh"]),
                Decimal(row["self_consumption_kwh"]) + Decimal(row["export_kwh"]),
            )
            self.assertEqual(
                Decimal(row["demand_kwh"]),
                Decimal(row["self_consumption_kwh"]) + Decimal(row["import_kwh"]),
            )

    def test_reject_invalid(self) -> None:
        for d in ("-1", "NaN", "Infinity", "", "0.0000001", "1000000001"):
            with self.subTest(d=d), self.assertRaises(ValueError):
                calculate_balance([interval(d, "1")], "UTC")
        for start in ("2026-01-01T00:00:00", "nonsense"):
            with self.subTest(start=start), self.assertRaises(ValueError):
                calculate_balance([interval("1", "1", start)], "UTC")
        with self.assertRaises(ValueError):
            calculate_balance(
                [
                    interval("1", "1"),
                    interval("1", "1", "2026-01-01T02:00:00+00:00", "2026-01-01T03:00:00+00:00"),
                ],
                "UTC",
            )
        with self.assertRaises(ValueError):
            calculate_balance(
                [
                    interval("1", "1"),
                    interval("1", "1", "2026-01-01T00:30:00+00:00", "2026-01-01T02:00:00+00:00"),
                ],
                "UTC",
            )
        with self.assertRaises(ValueError):
            calculate_balance([], "UTC")
        with self.assertRaises(ValueError):
            calculate_balance([interval("1", "1")], "Not/AZone")


if __name__ == "__main__":
    unittest.main()
