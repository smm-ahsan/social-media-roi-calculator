"""Unit tests for social_media_roi_calculator."""

import unittest

from social_media_roi_calculator import (
    calculate,
    format_csv,
    format_report,
    main,
    non_negative_int,
    non_negative_number,
)
import argparse


class TestCalculate(unittest.TestCase):
    def test_profitable_campaign_metrics(self):
        m = calculate(spend=500, impressions=40000, clicks=1200,
                      leads=90, customers=18, revenue=2700)
        self.assertAlmostEqual(m["ctr_percent"], 3.0)
        self.assertAlmostEqual(m["cpc"], 500 / 1200)
        self.assertAlmostEqual(m["cost_per_lead"], 500 / 90)
        self.assertAlmostEqual(m["lead_conversion_percent"], 20.0)
        self.assertAlmostEqual(m["cost_per_customer"], 500 / 18)
        self.assertAlmostEqual(m["roas"], 5.4)
        self.assertAlmostEqual(m["roi_percent"], 440.0)
        self.assertEqual(m["profit"], 2200)
        self.assertEqual(m["verdict"], "Profitable")

    def test_loss_verdict(self):
        m = calculate(spend=500, impressions=10000, clicks=200,
                      leads=10, customers=1, revenue=150)
        self.assertEqual(m["profit"], -350)
        self.assertEqual(m["verdict"], "Loss")
        self.assertLess(m["roi_percent"], 0)

    def test_break_even_verdict(self):
        m = calculate(spend=300, impressions=5000, clicks=100,
                      leads=20, customers=4, revenue=300)
        self.assertEqual(m["profit"], 0)
        self.assertEqual(m["verdict"], "Break-even")
        self.assertAlmostEqual(m["roas"], 1.0)
        self.assertAlmostEqual(m["roi_percent"], 0.0)

    def test_zero_divisions_return_none_not_crash(self):
        m = calculate(spend=0, impressions=0, clicks=0,
                      leads=0, customers=0, revenue=0)
        self.assertIsNone(m["ctr_percent"])
        self.assertIsNone(m["cpc"])
        self.assertIsNone(m["cost_per_lead"])
        self.assertIsNone(m["lead_conversion_percent"])
        self.assertIsNone(m["cost_per_customer"])
        self.assertIsNone(m["roas"])
        self.assertIsNone(m["roi_percent"])
        self.assertEqual(m["verdict"], "Break-even")

    def test_zero_spend_with_revenue(self):
        m = calculate(spend=0, impressions=1000, clicks=50,
                      leads=5, customers=2, revenue=200)
        self.assertIsNone(m["roas"])
        self.assertIsNone(m["roi_percent"])
        self.assertEqual(m["profit"], 200)
        self.assertEqual(m["verdict"], "Profitable")
        self.assertAlmostEqual(m["cpc"], 0.0)

    def test_report_shows_na_and_break_even_note(self):
        m = calculate(spend=100, impressions=0, clicks=0,
                      leads=0, customers=0, revenue=0)
        report = format_report(m, symbol="€")
        self.assertIn("n/a", report)
        self.assertIn("Break-even ROAS is 1.00x", report)
        self.assertIn("Verdict: Loss", report)

    def test_report_uses_currency_symbol(self):
        m = calculate(spend=100, impressions=1000, clicks=10,
                      leads=2, customers=1, revenue=250)
        self.assertIn("$100.00", format_report(m, symbol="$"))
        self.assertIn("€100.00", format_report(m))

    def test_csv_output_header_and_row(self):
        m = calculate(spend=500, impressions=40000, clicks=1200,
                      leads=90, customers=18, revenue=2700)
        lines = format_csv(m, campaign="June promo").splitlines()
        self.assertEqual(len(lines), 2)
        self.assertTrue(lines[0].startswith("campaign,spend,impressions"))
        self.assertIn("June promo,500,40000,1200,90,18,2700", lines[1])
        self.assertIn("Profitable", lines[1])

    def test_csv_zero_metrics_are_blank_not_crash(self):
        m = calculate(spend=0, impressions=0, clicks=0,
                      leads=0, customers=0, revenue=0)
        lines = format_csv(m).splitlines()
        self.assertEqual(len(lines), 2)
        self.assertIn("Break-even", lines[1])

    def test_negative_values_rejected(self):
        with self.assertRaises(argparse.ArgumentTypeError):
            non_negative_number("-5")
        with self.assertRaises(argparse.ArgumentTypeError):
            non_negative_int("-1")

    def test_main_runs_and_returns_zero(self):
        code = main(["--spend", "500", "--impressions", "40000",
                     "--clicks", "1200", "--leads", "90",
                     "--customers", "18", "--revenue", "2700"])
        self.assertEqual(code, 0)

    def test_main_csv_mode(self):
        code = main(["--spend", "500", "--revenue", "2700", "--csv"])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
