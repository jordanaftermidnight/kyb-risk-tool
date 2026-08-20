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

### Core Assessment
- 9 risk criteria evaluation with weighted scoring
- Critical criteria system: immediate rejection for high-risk selections in blocking criteria
- Assessment starting levels: choose between Low Risk or Medium Risk baseline
- Real-time calculation status with progress tracking
- Three-tier scoring system (Low/Medium/High) with baseline adjustments
- POA (Power of Attorney) verification integrated into Director/UBO citizenship assessment
- Monitoring framework ready for future integration (currently deactivated)

### Technical
- Client-side only — no data leaves your browser
- Offline operation, no server or backend required
- Auto-save with draft recovery
- Cross-browser support (Chrome 60+, Firefox 55+, Safari 12+, Edge 79+, IE11)
- Responsive design for desktop, tablet, and mobile
- JSON/print/clipboard export

### Compliance Output
- Automated recommendations: REJECT/BLOCK, Enhanced Due Diligence, Standard Due Diligence, Simplified Due Diligence
- ODD requirements: service agreement duration and review frequency based on risk level
- Audit-ready structured output suitable for regulatory review

## Usage

Open `index.html` in any modern browser, or visit the [live demo](https://jordanaftermidnight.github.io/kyb-risk-tool/). No server, no dependencies, no installation required. See [QUICK_START_GUIDE.md](QUICK_START_GUIDE.md) for a detailed walkthrough.

## Risk Assessment Methodology

### Scoring System
- Low Risk: 1 point per criterion
- Medium Risk: 2 points per criterion
- High Risk: 3 points per criterion

### Risk Levels
- 0-10 points: Low Risk (flat rate 10)
- 11-16 points: Medium Risk (flat rate 11)
- 17-25 points: High Risk (flat rate 17)
- 25+ points: automatic blocking (monitoring threshold)

### Critical Blocking Criteria
High-risk selections in these areas trigger immediate automatic rejection:
1. Jurisdiction of Company
2. Director / UBO — Citizenship / POA
3. Age of Company
4. Legal Structure & AML Status
5. Source of Wealth and Wallet Data

### Monitoring Module (deactivated, framework preserved)
The ongoing monitoring feature is deactivated pending integration with a dedicated monitoring matrix. Framework in place:
- Fraud/KYT Alerts: 1 point each
- Volume Control Issues: 5 points each
- PEP/Sanctions Issues: 5 points each
- Blocking threshold: 25+ monitoring points

## File Structure

```
├── index.html                        # Main application
├── README.md                        # This file
├── QUICK_START_GUIDE.md            # User instructions
├── CHANGELOG_v1.2.md               # Version 1.2 change log
├── LICENSE                         # Source-available license
└── assets/                         # Source scripts
    ├── kyb_risk_calculator.py      # Original Python implementation
    └── html_generator_script.py    # HTML generation script
```

## Version History

- **v1.2** (November 2025)
  - Renamed "Initial Risk Assessment" → "Risk Assessment" across all interfaces
  - Added POA (Power of Attorney) verification to Director / UBO — Citizenship
  - Updated risk descriptions to include POA references
  - Deactivated Ongoing Monitoring module (code preserved for future integration)
  - Repository cleanup: removed test files and old documentation
- **v1.1** (September 2025)
  - Added High Risk starting level option (17-point baseline)
  - Updated risk scoring ranges: Low 0-10, Medium 11-16, High 17-25
  - Fixed Reject button behavior (shows rejection reason without disabling form)
  - Enhanced calculation status display
- **v1.0** (September 2025) — Initial release

## Data Privacy

All assessment data remains on the user's device. No information is transmitted to external servers. The tool operates fully offline after initial page load.

## Compliance Note

This tool supports regulatory compliance efforts but does not replace professional judgment. All assessments should be reviewed by qualified compliance personnel before final decisions.

## License

Source-available. See [LICENSE](LICENSE) for details. All rights reserved.
