# Visual Inspection Checklist - Risk Control Matrix v1.1

## ✅ **CRITICAL FEATURES TO VERIFY**

### **1. Assessment Controls Section**
- [ ] **Assessment Starting Level** selector visible below client info
- [ ] **Calculation Status** panel visible with percentage display
- [ ] Two radio options: "Start from Low Risk" and "Start from Medium Risk"
- [ ] Status shows "Ready to start" initially
- [ ] Purple/blue styling consistent with overall design

### **2. Risk Criteria Changes**
- [ ] **Licensing Status section REMOVED** (should only see 9 criteria now)
- [ ] **X-mark criteria** show "AUTOMATIC BLOCK" in high-risk descriptions:
  - Jurisdiction of Company
  - Director/UBO Citizenship  
  - Age of Company
  - Legal Structure & AML Status
  - SOW and Wallet Data
- [ ] **Non-X-mark criteria** do NOT show "AUTOMATIC BLOCK"

### **3. Calculation Status Updates**
- [ ] **Progress tracking**: Status updates as you select criteria
- [ ] **Percentage display**: Large, visible percentage (0% to 100%)
- [ ] **Status text**: Changes from "Ready to start" → "X/9 criteria completed" → "Ready to calculate"
- [ ] **Visual feedback**: Different colors/styles for different states

### **4. X-Mark Blocking Test**
**Test Steps:**
1. Set any X-mark criterion to "High Risk" (jurisdiction, citizenship, age, legal structure, or SOW)
2. Fill in all other criteria as Low/Medium
3. Click "Calculate Risk Assessment"

**Expected Result:**
- [ ] **Immediate blocking** - no normal calculation
- [ ] **"BLOCKED" in large red text**
- [ ] **Warning section** with specific blocking issues listed
- [ ] **"AUTOMATIC REJECTION" risk level**
- [ ] **Export options** still available for blocked results

### **5. Starting Level Functionality**
**Test Low Baseline:**
1. Select "Start from Low Risk"
2. Fill all criteria as "Low Risk" 
3. Calculate

**Expected Result:**
- [ ] **Total Score**: Around 9-10 points
- [ ] **Recommendation**: "SIMPLIFIED DUE DILIGENCE"

**Test Medium Baseline:**
1. Select "Start from Medium Risk"  
2. Fill all criteria as "Low Risk"
3. Calculate

**Expected Result:**
- [ ] **Total Score**: Around 14-15 points (baseline +5)
- [ ] **Recommendation**: "STANDARD DUE DILIGENCE"

### **6. Responsive Design**
**Desktop (>768px):**
- [ ] Assessment controls in **side-by-side layout**
- [ ] Level selector on left, status display on right
- [ ] Full-width purple/blue panel

**Mobile (<768px):**
- [ ] Assessment controls **stacked vertically**
- [ ] Level selector above status display
- [ ] Both sections full-width
- [ ] Text remains readable

### **7. Integration with Existing Features**
- [ ] **Auto-save** still works with new fields
- [ ] **Progress bar** integrates with calculation status
- [ ] **Error handling** works with new validation
- [ ] **Export functions** include starting level info

---

## 🚨 **CRITICAL ISSUES TO WATCH FOR**

### **Potential Problems:**
1. **JavaScript Errors**: Check browser console (F12) for any errors
2. **CSS Layout Issues**: Assessment controls not displaying correctly
3. **Calculation Logic**: X-marks not triggering blocks properly
4. **Starting Level**: Baseline scoring not applying correctly
5. **Missing Elements**: Status display or level selector not appearing
6. **Responsive Breaks**: Layout breaking on mobile devices

### **Immediate Fixes Needed If:**
- ❌ X-mark high-risk selections don't trigger blocking
- ❌ Licensing Status section still appears (should be removed)
- ❌ Calculation status doesn't update during progress
- ❌ Starting level selection doesn't affect scoring
- ❌ Assessment controls don't display properly
- ❌ Mobile layout is broken or unreadable

---

## 📝 **TESTING SEQUENCE**

### **Quick Verification (5 minutes):**
1. **Visual Check**: Open tool, verify new sections appear
2. **X-Mark Test**: Set jurisdiction to "High Risk", verify blocking
3. **Level Test**: Switch between Low/Medium baseline, verify status update
4. **Mobile Test**: Resize browser to mobile width, check layout

### **Comprehensive Test (15 minutes):**
1. **All X-Mark Criteria**: Test each blocking criterion individually
2. **Starting Level Scoring**: Verify baseline affects final scores
3. **Status Display**: Check all percentage/status transitions
4. **Responsive Design**: Test multiple screen sizes
5. **Integration**: Verify auto-save, export, error handling still work

### **Final Verification:**
- [ ] **No JavaScript console errors**
- [ ] **All new features functional**
- [ ] **Existing features still work**
- [ ] **Professional appearance maintained**
- [ ] **Mobile experience acceptable**

---

## ✅ **APPROVAL CRITERIA**

**Ready for Production When:**
- ✅ All X-mark blocking works correctly
- ✅ Calculation status displays properly  
- ✅ Starting level affects scoring as expected
- ✅ Responsive design functions on all devices
- ✅ No breaking changes to existing functionality
- ✅ Professional visual appearance maintained

**APPROVED FOR DEPLOYMENT: [ ] YES [ ] NO**

**Notes:**
_____________________
_____________________
_____________________