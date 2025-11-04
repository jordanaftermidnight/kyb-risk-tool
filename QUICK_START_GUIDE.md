# **KYB Risk Assessment Tool - Quick Start Guide**

**Version:** 1.2 | **For Internal Use Only**
**Developer:** Jordan After Midnight | **Product Owner:** George Dorochov

---

## **Overview**

The KYB Risk Assessment Tool is a comprehensive, offline-capable web application for conducting Know Your Business (KYB) risk evaluations. It assesses 9 risk criteria (including POA verification) and provides automated recommendations for compliance teams.

---

## **Quick Launch**

### **Step 1: Open the Tool**
1. Double-click `KYB Risk Assessment Tool.html`
2. It will open in your default web browser
3. No internet required - works completely offline

### **Step 2: Fill in Client Information**
- **Client/Company Name**: Enter the business being assessed
- **Assessment conducted by**: Enter your name

### **Step 3: Choose Assessment Starting Level**
- Select "Start from Low Risk", "Start from Medium Risk", or "Start from High Risk"
- **Low Risk**: 0 baseline points
- **Medium Risk**: 11 baseline points  
- **High Risk**: 17 baseline points
- **Note**: Critical criteria set to HIGH automatically trigger rejection

### **Step 4: Complete Risk Assessment**
- Work through all 9 risk criteria  
- Select Low, Medium, or High risk for each
- Progress bar and calculation status show your completion
- **Critical**: Critical criteria have "Reject" buttons for immediate assessment indication
- **Reject Button**: Shows what would happen if HIGH risk is selected (displays rejection reason at 100%, form remains active for testing)

### **Step 5: Calculate Results**
- Click "Calculate Risk Assessment"
- View comprehensive results with recommendation
- Export as JSON, Print, or Copy results

---

## **Understanding Risk Criteria**

### **CRITICAL CRITERIA** (Auto-reject if HIGH risk)
1. **Jurisdiction of Company** - Based on VQF risk table
2. **Director / UBO - Citizenship / POA** - Passport/ID and POA verification
3. **Age of Company** - Registry incorporation date
4. **Legal Structure & AML** - Corporate complexity
5. **SOW and Wallet Data** - Source of wealth verification

### **STANDARD CRITERIA** (Scoring only)
6. **Delivery Channel** - Website/app security
7. **Product Data** - Business type compatibility
8. **OSINT & PEP/Sanctions** - Background screening
9. **Expected Trade Volume** - Annual transaction volume

---

## **Risk Scoring System**

### **Point Values**
- **Low Risk**: 1 point each
- **Medium Risk**: 2 points each  
- **High Risk**: 3 points each

### **Risk Levels & Flat Rates**
- **0-10 points**: LOW risk → Flat rate 10
- **11-16 points**: MEDIUM risk → Flat rate 11
- **17-25 points**: HIGH risk → Flat rate 17
- **25+ points**: Automatic blocking (monitoring threshold)

### **Monitoring Module (Currently Deactivated)**
The ongoing monitoring feature has been deactivated in v1.2 and will be reintegrated with a dedicated monitoring matrix in a future release. The scoring framework is preserved in the code:
- **Fraud Alerts**: 1 point each
- **Volume Controls**: 5 points each
- **PEP/Sanctions**: 5 points each
- **Blocking threshold**: 25+ monitoring points

---

## **Automated Recommendations**

| Risk Level | Monitoring | Blocking Issues | Recommendation |
|------------|------------|-----------------|----------------|
| Any | 25+ points | Any | **REJECT/BLOCK** |
| Any | Any | High critical criteria | **REJECT/BLOCK** |
| High | <25 points | None | **ENHANCED DUE DILIGENCE** |
| Medium | <25 points | None | **STANDARD DUE DILIGENCE** |
| Low | <25 points | None | **SIMPLIFIED DUE DILIGENCE** |

---

## **Smart Features**

### **Auto-Save System**
- Automatically saves your progress every 2 seconds
- Recovers unsaved work if browser closes
- Asks to restore draft when you return

### **Enhanced Error Handling**  
- Professional error dialogs (not basic alerts)
- Highlights missing criteria in red
- Guides you to incomplete sections
- Input validation prevents invalid data

### **Export Options**
- **JSON Export**: Machine-readable data file
- **Print**: Professional report format  
- **Copy**: Text format for pasting

---

## **System Requirements**

### **Supported Browsers**
- Chrome 60+ 
- Firefox 55+
- Safari 12+
- Edge 79+
- Internet Explorer 11

### **Device Compatibility**
- Desktop computers
- Tablets (iPad, Android)
- Mobile phones (responsive design)
- Works offline after initial load

---

## **Troubleshooting**

### **Common Issues**

**Q: Tool won't open**
- A: Try right-click → "Open with" → Select web browser

**Q: Progress not saving**  
- A: Check browser storage settings, clear cache if full

**Q: Export not working**
- A: Ensure pop-ups are allowed in browser settings

**Q: Results look wrong**
- A: Verify all 9 criteria are completed before calculating

**Q: Mobile display issues**
- A: Rotate to landscape mode for better experience

### **Need Help?**
- Check browser console (F12) for error messages
- Ensure JavaScript is enabled in browser
- Try in incognito/private mode to rule out extensions

---

## **Example Walkthrough**

### **Scenario: Medium-Risk FinTech Assessment**

**Client Info:**
- Name: "TechPay Solutions"  
- Assessor: "Jane Doe"

**Risk Selections:**
1. Jurisdiction: **Low** (UK-based)
2. Citizenship / POA: **Low** (UK nationals, valid POA)
3. Company Age: **Medium** (18 months old)
4. Legal Structure: **Low** (Simple structure, good AML)
5. Delivery Channel: **Low** (Secure platform)
6. Product Data: **Medium** (Payment processing)
7. OSINT: **Low** (Clean background)
8. Trade Volume: **Medium** (€500K annually)
9. SOW/Wallet: **Low** (Verified funding)

**Note:** Monitoring data is not included in this assessment (feature currently deactivated)

**Expected Result:**
- Initial Score: 13 points
- Risk Level: MEDIUM
- Recommendation: **STANDARD DUE DILIGENCE**
- ODD Requirements: 2-year agreement, 2-year reviews

---

## **Important Notes**

### **Internal Use Only**
- This tool is for internal compliance assessments only
- Not for commercial distribution or public use
- Contains proprietary risk methodology

### **Data Privacy**
- All data stays on your device (offline tool)
- No information transmitted to external servers
- Clear browser data to remove saved drafts

### **Version Control**
- Current version: **1.2**
- Check with Product Owner for updates
- Report issues to development team

---

## **Best Practices**

### **Before Assessment**
- [ ] Gather all client documentation
- [ ] Review VQF jurisdictional risk tables
- [ ] Prepare OSINT research findings
- [ ] Collect wallet/transaction data

### **During Assessment** 
- [ ] Complete all criteria systematically
- [ ] Use "Medium" when uncertain between Low/High
- [ ] Document rationale for High-risk selections
- [ ] Double-check monitoring figures

### **After Assessment**
- [ ] Review recommendation makes business sense
- [ ] Export results for record-keeping  
- [ ] Share findings with senior team if blocked
- [ ] Schedule ODD review dates per recommendation

---

**You're ready to conduct professional KYB risk assessments.**

*For technical support or methodology questions, contact the development team.*