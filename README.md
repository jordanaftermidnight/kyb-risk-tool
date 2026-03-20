# KYB Risk Assessment Tool

A comprehensive Know Your Business (KYB) risk evaluation tool built for Swiss regulatory compliance frameworks.

**[Try the live demo](https://jordanaftermidnight.github.io/kyb-risk-tool/)**

## What It Does

This tool provides a structured risk assessment workflow for evaluating corporate clients against regulatory compliance criteria. It calculates an overall risk score based on multiple weighted factors:

- **Jurisdiction of the Company** (blocking criterion)
- **Director / UBO Citizenship & Proof of Address** (blocking criterion)
- **Age of the Company** (blocking criterion)
- **Legal Structure & AML Status** (blocking criterion)
- **Delivery Channel Data**
- **Product Data**
- **OSINT & PEP/Sanctions/Adverse Media**
- **Expected Trade Volume**
- **Source of Wealth & Wallet Data**

Each criterion can be marked as low, medium, or high risk, with blocking criteria that can trigger automatic rejection.

## Features

- Client-side only — no data leaves your browser
- Weighted risk scoring with configurable starting levels
- Blocking criteria with automatic rejection logic
- Detailed risk breakdown with per-criterion analysis
- PDF-ready assessment reports
- Responsive design for desktop and tablet use

## Usage

Open `index.html` in any modern browser, or visit the [live demo](https://jordanaftermidnight.github.io/kyb-risk-tool/). No server, no dependencies, no installation required.

## License

Source-available. See [LICENSE](LICENSE) for details. All rights reserved.
