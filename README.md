# KYB Risk Assessment Tool

**Version:** 1.1  
**Developer:** Jordan After Midnight  
**Product Owner:** George Dorochov  
**Status:** Internal Use Only

## Overview

The KYB Risk Assessment Tool is a comprehensive web-based application designed for conducting Know Your Business (KYB) risk evaluations. This tool provides standardized assessment criteria, automated scoring, and compliance recommendations for internal risk management processes.

## Features

### Core Assessment
- **9 Risk Criteria Evaluation**: Comprehensive assessment covering jurisdiction, citizenship, company age, legal structure, delivery channels, products, OSINT findings, trade volume, and source of wealth
- **Critical Criteria System**: Immediate rejection for high-risk selections in critical blocking criteria
- **Assessment Starting Levels**: Choose between Low Risk or Medium Risk baseline scoring
- **Real-Time Calculation Status**: Live progress tracking with percentage and status updates
- **Automated Risk Scoring**: Three-tier scoring system (Low/Medium/High) with baseline adjustments
- **Monitoring Integration**: Ongoing monitoring scores for fraud alerts, volume controls, and PEP/sanctions issues

### Technical Capabilities
- **Offline Operation**: Fully functional without internet connectivity
- **Auto-Save System**: Automatic progress saving with draft recovery
- **Cross-Browser Support**: Compatible with modern browsers including IE11
- **Responsive Design**: Optimized for desktop, tablet, and mobile devices
- **Export Functionality**: JSON, print, and clipboard export options

### Compliance Features
- **Automated Recommendations**: REJECT/BLOCK, Enhanced Due Diligence, Standard Due Diligence, or Simplified Due Diligence
- **ODD Requirements**: Service agreement duration and review frequency based on risk level
- **Audit Trail**: Comprehensive data capture for compliance documentation
- **Professional Reporting**: Structured output suitable for regulatory review

## Quick Start

1. Open `KYB Risk Assessment Tool.html` in your web browser
2. Complete client information fields
3. Assess all 10 risk criteria
4. Add monitoring data if applicable
5. Calculate results and review recommendations
6. Export assessment for record-keeping

For detailed instructions, see [QUICK_START_GUIDE.md](QUICK_START_GUIDE.md)

## File Structure

```
KYB-Risk-Assessment-tool/
├── KYB Risk Assessment Tool.html    # Main application
├── README.md                        # Project overview
├── QUICK_START_GUIDE.md            # User instructions
├── LICENSE                         # Internal use license
├── docs/                           # Documentation
│   ├── enhancement_roadmap.md      # Development roadmap
│   ├── final_test_report.md        # Testing documentation
│   └── ENHANCEMENT_COMPLETE.md     # Feature completion report
├── tests/                          # Test suite
│   ├── test_kyb_html.js           # Core logic tests
│   ├── enhanced_test_suite.js      # Enhancement validation
│   ├── error_handling_test.js      # Error handling tests
│   └── browser_test_kyb.html       # Browser testing interface
└── assets/                         # Source files
    ├── kyb_risk_calculator.py      # Original Python implementation
    └── html_generator_script.py    # HTML generation script
```

## System Requirements

### Supported Browsers
- Chrome 60+
- Firefox 55+
- Safari 12+
- Edge 79+
- Internet Explorer 11

### Supported Devices
- Desktop computers (Windows, macOS, Linux)
- Tablets (iOS, Android)
- Mobile phones (responsive interface)

## Risk Assessment Methodology

### Scoring System
- **Low Risk**: 1 point per criterion
- **Medium Risk**: 2 points per criterion
- **High Risk**: 3 points per criterion

### Risk Levels
- **0-10 points**: Low Risk (Flat rate: 10)
- **11-16 points**: Medium Risk (Flat rate: 11)
- **17-25 points**: High Risk (Flat rate: 17)
- **25+ points**: Automatic blocking (monitoring threshold)

### Critical Blocking Criteria
High-risk selections in these areas trigger immediate automatic rejection:
1. Jurisdiction of Company
2. Director/UBO Citizenship  
3. Age of Company
4. Legal Structure & AML Status
5. SOW and Wallet Data

**Note**: These criteria are marked as "Critical" and include Reject buttons for immediate assessment halt.

### Monitoring Thresholds
- Fraud/KYT Alerts: 1 point each
- Volume Control Issues: 5 points each
- PEP/Sanctions Issues: 5 points each
- **Blocking threshold**: 25+ monitoring points

## Development

### Testing
Run the comprehensive test suite:
- `test_kyb_html.js` - Core functionality tests
- `enhanced_test_suite.js` - Enhancement validation
- `error_handling_test.js` - Error handling verification

### Version History
- **v1.1** (September 2025) - Major enhancements:
  - Added High Risk starting level option (17-point baseline)
  - Updated risk scoring ranges: Low 0-10, Medium 11-16, High 17-25
  - Fixed Reject button functionality (shows rejection reason without disabling form)
  - Cleaned up terminology: "Critical" criteria with "Reject" buttons
  - Enhanced calculation status display with real-time updates
  - Improved button sizing consistency across all risk options
- **v1.0** (September 2025) - Initial release with full assessment capability

## Support

For technical issues or methodology questions:
- Contact the development team
- Review documentation in `/docs` folder
- Check browser console for error messages (F12)

## Important Notes

### Internal Use Only
This tool is developed for internal compliance assessments and is not intended for commercial distribution or public use. It contains proprietary risk assessment methodologies.

### Data Privacy
All assessment data remains on the user's device. No information is transmitted to external servers. The tool operates completely offline after initial loading.

### Compliance
This tool supports regulatory compliance efforts but does not replace professional judgment. All assessments should be reviewed by qualified compliance personnel before final decisions.

## License

This project is for internal use only. See [LICENSE](LICENSE) for details.