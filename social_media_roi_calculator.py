#!/usr/bin/env python3
"""Social Media ROI Calculator.

A small, dependency-free command-line tool for small businesses and
marketing agencies to measure whether a social media advertising
campaign actually made money.

Given ad spend, impressions, clicks, leads, customers and revenue it
reports CTR, CPC, cost per lead, lead conversion rate, cost per
customer, ROAS, ROI percent, profit and a plain-English verdict.

Example:
    python3 social_media_roi_calculator.py --spend 500 --impressions 40000 \
        --clicks 1200 --leads 90 --customers 18 --revenue 2700
"""

import argparse
import csv
import io
import sys


def safe_div(numerator, denominator):
    """Return numerator / denominator, or None when it cannot be computed."""
    if denominator is None or denominator == 0:
        return None
    return numerator / denominator


def calculate(spend, impressions, clicks, leads, customers, revenue):
    """Compute campaign metrics. Any metric with a zero denominator is None."""
    profit = revenue - spend
    roas = safe_div(revenue, spend)
    roi_percent = None
    if spend != 0:
        roi_percent = (profit / spend) * 100

    if profit > 0:
        verdict = "Profitable"
    elif profit < 0:
        verdict = "Loss"
    else:
        verdict = "Break-even"

    return {
        "spend": spend,
        "impressions": impressions,
        "clicks": clicks,
        "leads": leads,
        "customers": customers,
        "revenue": revenue,
        "ctr_percent": _pct(safe_div(clicks, impressions)),
        "cpc": safe_div(spend, clicks),
        "cost_per_lead": safe_div(spend, leads),
        "lead_conversion_percent": _pct(safe_div(customers, leads)),
        "cost_per_customer": safe_div(spend, customers),
        "roas": roas,
        "roi_percent": roi_percent,
        "profit": profit,
        "verdict": verdict,
    }


def _pct(ratio):
    return None if ratio is None else ratio * 100


def fmt_money(value, symbol):
    if value is None:
        return "n/a"
    sign = "-" if value < 0 else ""
    return f"{sign}{symbol}{abs(value):,.2f}"


def fmt_percent(value):
    return "n/a" if value is None else f"{value:.2f}%"


def fmt_ratio(value):
    return "n/a" if value is None else f"{value:.2f}x"


def format_report(metrics, symbol="€", campaign=None):
    lines = []
    title = "Social Media ROI Report"
    if campaign:
        title += f" — {campaign}"
    lines.append(title)
    lines.append("=" * len(title))
    lines.append(f"Ad spend:              {fmt_money(metrics['spend'], symbol)}")
    lines.append(f"Impressions:           {metrics['impressions']:,}")
    lines.append(f"Clicks:                {metrics['clicks']:,}")
    lines.append(f"Leads:                 {metrics['leads']:,}")
    lines.append(f"Customers:             {metrics['customers']:,}")
    lines.append(f"Revenue:               {fmt_money(metrics['revenue'], symbol)}")
    lines.append("")
    lines.append(f"CTR (click-through):   {fmt_percent(metrics['ctr_percent'])}")
    lines.append(f"CPC (cost per click):  {fmt_money(metrics['cpc'], symbol)}")
    lines.append(f"Cost per lead:         {fmt_money(metrics['cost_per_lead'], symbol)}")
    lines.append(
        f"Lead conversion rate:  {fmt_percent(metrics['lead_conversion_percent'])}"
    )
    lines.append(
        f"Cost per customer:     {fmt_money(metrics['cost_per_customer'], symbol)}"
    )
    lines.append(f"ROAS:                  {fmt_ratio(metrics['roas'])}")
    lines.append(f"ROI:                   {fmt_percent(metrics['roi_percent'])}")
    lines.append(f"Profit:                {fmt_money(metrics['profit'], symbol)}")
    lines.append("")
    lines.append(
        "Break-even ROAS is 1.00x: revenue must at least equal ad spend "
        "before any other costs."
    )
    lines.append(f"Verdict: {metrics['verdict']}")
    return "\n".join(lines)


CSV_FIELDS = [
    "campaign",
    "spend",
    "impressions",
    "clicks",
    "leads",
    "customers",
    "revenue",
    "ctr_percent",
    "cpc",
    "cost_per_lead",
    "lead_conversion_percent",
    "cost_per_customer",
    "roas",
    "roi_percent",
    "profit",
    "verdict",
]


def format_csv(metrics, campaign=""):
    """Return a CSV header row plus one data row, ready to append monthly."""
    def num(value):
        return "" if value is None else f"{value:.4f}".rstrip("0").rstrip(".")

    row = {
        "campaign": campaign,
        "spend": num(metrics["spend"]),
        "impressions": metrics["impressions"],
        "clicks": metrics["clicks"],
        "leads": metrics["leads"],
        "customers": metrics["customers"],
        "revenue": num(metrics["revenue"]),
        "ctr_percent": num(metrics["ctr_percent"]),
        "cpc": num(metrics["cpc"]),
        "cost_per_lead": num(metrics["cost_per_lead"]),
        "lead_conversion_percent": num(metrics["lead_conversion_percent"]),
        "cost_per_customer": num(metrics["cost_per_customer"]),
        "roas": num(metrics["roas"]),
        "roi_percent": num(metrics["roi_percent"]),
        "profit": num(metrics["profit"]),
        "verdict": metrics["verdict"],
    }
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerow(row)
    return buffer.getvalue().rstrip("\n")


def non_negative_number(text):
    try:
        value = float(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a number: {text!r}")
    if value < 0:
        raise argparse.ArgumentTypeError("value must not be negative")
    return value


def non_negative_int(text):
    try:
        value = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not a whole number: {text!r}")
    if value < 0:
        raise argparse.ArgumentTypeError("value must not be negative")
    return value


def build_parser():
    parser = argparse.ArgumentParser(
        prog="social_media_roi_calculator.py",
        description=(
            "Social media ROI calculator: work out CTR, CPC, cost per lead, "
            "lead conversion rate, cost per customer, ROAS, ROI percent and "
            "profit for a Facebook, Instagram, TikTok or other social media "
            "advertising campaign."
        ),
        epilog=(
            "Example: python3 social_media_roi_calculator.py --spend 500 "
            "--impressions 40000 --clicks 1200 --leads 90 --customers 18 "
            "--revenue 2700"
        ),
    )
    parser.add_argument(
        "--spend", type=non_negative_number, required=True,
        help="total ad spend for the campaign, e.g. 500",
    )
    parser.add_argument(
        "--impressions", type=non_negative_int, default=0,
        help="how many times the ad was shown (default: 0)",
    )
    parser.add_argument(
        "--clicks", type=non_negative_int, default=0,
        help="how many clicks the ad received (default: 0)",
    )
    parser.add_argument(
        "--leads", type=non_negative_int, default=0,
        help="how many leads the campaign generated (default: 0)",
    )
    parser.add_argument(
        "--customers", "--sales", dest="customers", type=non_negative_int,
        default=0,
        help="how many leads became paying customers or sales (default: 0)",
    )
    parser.add_argument(
        "--revenue", type=non_negative_number, required=True,
        help="total revenue from those customers, e.g. 2700",
    )
    parser.add_argument(
        "--currency", default="€",
        help="currency symbol to print before money values (default: €)",
    )
    parser.add_argument(
        "--campaign", default="",
        help="optional campaign name shown in the report and CSV row",
    )
    parser.add_argument(
        "--csv", action="store_true",
        help="print a CSV header and one data row instead of the report, "
             "for monthly tracking in a spreadsheet",
    )
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    metrics = calculate(
        spend=args.spend,
        impressions=args.impressions,
        clicks=args.clicks,
        leads=args.leads,
        customers=args.customers,
        revenue=args.revenue,
    )
    if args.csv:
        print(format_csv(metrics, campaign=args.campaign))
    else:
        print(format_report(metrics, symbol=args.currency, campaign=args.campaign))
    return 0


if __name__ == "__main__":
    sys.exit(main())
