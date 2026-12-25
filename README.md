# Social Media ROI Calculator — ROAS, Cost Per Lead and Ad Profit for Small Businesses

A free, dependency-free Python command-line tool that works as a **social media ROI calculator** for small businesses, freelancers and marketing agencies. Enter your ad spend, impressions, clicks, leads, customers and revenue from a Facebook, Instagram, TikTok or LinkedIn campaign, and it instantly reports **ROAS**, **cost per lead**, CTR, CPC, lead conversion rate, cost per customer, ROI percent and profit — with a clear profitable, break-even or loss verdict.

Built for small business marketing where every euro of ad budget has to justify itself. No spreadsheet formulas to remember, no sign-up, no internet needed.

## What it does

- Calculates **CTR** (click-through rate) from impressions and clicks
- Calculates **CPC** (cost per click) and **cost per lead**
- Calculates **lead conversion rate** (leads that became paying customers)
- Calculates **cost per customer** (customer acquisition cost)
- Calculates **ROAS** (return on ad spend) and **ROI percent**
- Shows total **profit** and a plain-English verdict: Profitable, Break-even or Loss
- Reminds you that break-even ROAS is 1.00x before other business costs
- Handles zero values gracefully: metrics that cannot be computed show `n/a` instead of crashing
- Optional `--csv` output so agencies can track campaigns month by month in a spreadsheet
- Currency symbol option, defaults to the euro sign (€)

## Install

Requires Python 3.8 or newer. No third-party packages — standard library only.

```bash
git clone https://github.com/smm-ahsan/social-media-roi-calculator.git
cd social-media-roi-calculator
python3 social_media_roi_calculator.py --help
```

Or simply download `social_media_roi_calculator.py` and run it directly.

## Usage

### Basic campaign report

```bash
python3 social_media_roi_calculator.py --spend 500 --impressions 40000 --clicks 1200 --leads 90 --customers 18 --revenue 2700
```

Real output:

```text
Social Media ROI Report
=======================
Ad spend:              €500.00
Impressions:           40,000
Clicks:                1,200
Leads:                 90
Customers:             18
Revenue:               €2,700.00

CTR (click-through):   3.00%
CPC (cost per click):  €0.42
Cost per lead:         €5.56
Lead conversion rate:  20.00%
Cost per customer:     €27.78
ROAS:                  5.40x
ROI:                   440.00%
Profit:                €2,200.00

Break-even ROAS is 1.00x: revenue must at least equal ad spend before any other costs.
Verdict: Profitable
```

### A losing campaign, with a different currency

```bash
python3 social_media_roi_calculator.py --spend 300 --impressions 15000 --clicks 240 --leads 12 --customers 2 --revenue 180 --currency '$'
```

```text
Social Media ROI Report
=======================
Ad spend:              $300.00
Impressions:           15,000
Clicks:                240
Leads:                 12
Customers:             2
Revenue:               $180.00

CTR (click-through):   1.60%
CPC (cost per click):  $1.25
Cost per lead:         $25.00
Lead conversion rate:  16.67%
Cost per customer:     $150.00
ROAS:                  0.60x
ROI:                   -40.00%
Profit:                -$120.00

Break-even ROAS is 1.00x: revenue must at least equal ad spend before any other costs.
Verdict: Loss
```

### CSV output for monthly tracking

```bash
python3 social_media_roi_calculator.py --spend 500 --impressions 40000 --clicks 1200 --leads 90 --customers 18 --revenue 2700 --campaign "June promo" --csv
```

```text
campaign,spend,impressions,clicks,leads,customers,revenue,ctr_percent,cpc,cost_per_lead,lead_conversion_percent,cost_per_customer,roas,roi_percent,profit,verdict
June promo,500,40000,1200,90,18,2700,3,0.4167,5.5556,20,27.7778,5.4,440,2200,Profitable
```

Append the data row to a spreadsheet each month to compare campaign performance over time.

### Options

| Option | Meaning |
| --- | --- |
| `--spend` | Total ad spend (required) |
| `--impressions` | Times the ad was shown |
| `--clicks` | Clicks the ad received |
| `--leads` | Leads generated |
| `--customers` / `--sales` | Leads that became paying customers |
| `--revenue` | Total revenue from those customers (required) |
| `--currency` | Currency symbol to print, default `€` |
| `--campaign` | Optional campaign name for the report and CSV row |
| `--csv` | Print a CSV header and one data row instead of the report |

Negative values are rejected with a clear error message.

## Features

- Pure Python standard library, runs anywhere Python 3 runs
- Works for Meta Ads, TikTok Ads, LinkedIn Ads, Google Ads and any paid social campaign
- Zero-safe maths: no division-by-zero crashes, missing metrics show `n/a`
- Human-readable report plus machine-readable CSV mode
- Input validation for negative numbers
- Unit tested with `unittest`

## Tests

```bash
python3 -m unittest test_social_media_roi_calculator -v
```

All 12 tests pass, covering profitable, loss and break-even campaigns, zero-division handling, CSV output, currency symbols and input validation.

## Examples

See [`examples/example-campaign.txt`](examples/example-campaign.txt) for worked example commands and outputs.

## License

MIT License. Copyright (c) 2026 SMM Ahsan.

Made by [SMM Ahsan](https://smmahsan.com) — social media marketing for small businesses in Malta and beyond.
