#!/usr/bin/env python3
"""
KYB Risk Matrix Calculator
Comprehensive risk assessment tool based on KYB documentation
"""

import json
from datetime import datetime
from typing import Dict, List, Tuple, Any

class KYBRiskCalculator:
    def __init__(self):
        # Initial risk control criteria weights and scoring
        self.initial_criteria = {
            'jurisdiction_company': {
                'name': 'Jurisdiction of the Company',
                'weight': 1,
                'blocking': True,  # Can block onboarding
                'scores': {
                    'low': 1,      # Low-risk jurisdiction
                    'medium': 2,   # Medium-risk jurisdiction  
                    'high': 3      # High-risk jurisdiction
                }
            },
            'director_ubo_citizenship': {
                'name': 'Director / UBO - Citizenship / POA',
                'weight': 1,
                'blocking': True,
                'scores': {
                    'low': 1,      # Low-risk jurisdiction citizenship, valid POA
                    'medium': 2,   # Medium-risk jurisdiction citizenship, POA verified
                    'high': 3      # High-risk jurisdiction citizenship or POA issues
                }
            },
            'company_age': {
                'name': 'Age of the Company',
                'weight': 1,
                'blocking': False,
                'scores': {
                    'low': 1,      # More than 2 years
                    'medium': 2,   # From 1 to 2 years
                    'high': 3      # Less than 1 year
                }
            },
            'legal_structure_aml': {
                'name': 'Legal Structure Status and AML',
                'weight': 1,
                'blocking': True,
                'scores': {
                    'low': 1,      # Simple 1-tier, proper AML
                    'medium': 2,   # Not more than 2 tiers, Limited AML
                    'high': 3      # Above 2-tier, no AML
                }
            },
            'licensing_status': {
                'name': 'Licensing Status',
                'weight': 1,
                'blocking': True,
                'scores': {
                    'low': 1,      # Proper license
                    'medium': 2,   # Formal license
                    'high': 3      # No license
                }
            },
            'delivery_channel': {
                'name': 'Delivery Channel Data/Content',
                'weight': 1,
                'blocking': False,
                'scores': {
                    'low': 1,      # No risks
                    'medium': 2,   # Minor issues
                    'high': 3      # Major issues
                }
            },
            'product_data': {
                'name': 'Product Data',
                'weight': 1,
                'blocking': False,
                'scores': {
                    'low': 1,      # No risks
                    'medium': 2,   # Minor issues
                    'high': 3      # Major issues
                }
            },
            'osint_pep_sanctions': {
                'name': 'OSINT and PEP/Sanctions/Adverse Media',
                'weight': 1,
                'blocking': False,
                'scores': {
                    'low': 1,      # No risks
                    'medium': 2,   # Minor issues
                    'high': 3      # Major issues
                }
            },
            'trade_volume': {
                'name': 'Expected Trade Volume',
                'weight': 1,
                'blocking': False,
                'scores': {
                    'low': 1,      # From 0-150K USD per year
                    'medium': 2,   # From 150K to 200K USD per year
                    'high': 3      # Above 200k USD per year
                }
            },
            'sow_wallet_data': {
                'name': 'SOW and Wallet Data',
                'weight': 1,
                'blocking': True,
                'scores': {
                    'low': 1,      # No risks
                    'medium': 2,   # Minor issues
                    'high': 3      # Major issues
                }
            }
        }
        
        # Ongoing monitoring criteria
        self.ongoing_criteria = {
            'fraud_kyt_alerts': {
                'name': 'Fraud/KYT Alerts Generated/Content',
                'weight': 1,
                'max_score': 25  # Block if reached
            },
            'trade_volume_controls': {
                'name': 'Trade Volume Controls from Redirections', 
                'weight': 5,
                'max_score': 25
            },
            'pep_sanctions_odd': {
                'name': 'PEP and Sanctions/Legal Issues Detected/ODD',
                'weight': 5,
                'max_score': 25
            }
        }
        
        # Risk level thresholds and flat rates
        self.risk_thresholds = {
            'low': {'max_score': 10, 'flat_rate': 10},
            'medium': {'max_score': 16, 'flat_rate': 11},
            'high': {'min_score': 17, 'flat_rate': 17}
        }

    def calculate_initial_risk_score(self, scores: Dict[str, str]) -> Tuple[int, str, List[str]]:
        """Calculate initial risk score based on criteria scores"""
        total_score = 0
        blocking_issues = []
        
        for criterion, score_level in scores.items():
            if criterion not in self.initial_criteria:
                continue
                
            criterion_info = self.initial_criteria[criterion]
            score = criterion_info['scores'][score_level]
            total_score += score * criterion_info['weight']
            
            # Check for blocking conditions
            if criterion_info['blocking'] and score_level == 'high':
                blocking_issues.append(f"High risk in {criterion_info['name']}")
        
        # Determine risk level
        risk_level = self._determine_initial_risk_level(total_score)
        
        return total_score, risk_level, blocking_issues

    def calculate_ongoing_risk_score(self, monitoring_scores: Dict[str, int]) -> Tuple[int, bool]:
        """Calculate ongoing monitoring risk score"""
        total_ongoing = 0
        block_required = False
        
        for criterion, count in monitoring_scores.items():
            if criterion not in self.ongoing_criteria:
                continue
                
            criterion_info = self.ongoing_criteria[criterion]
            weighted_score = count * criterion_info['weight']
            total_ongoing += weighted_score
            
            # Check if blocking threshold reached
            if weighted_score >= criterion_info['max_score']:
                block_required = True
        
        return total_ongoing, block_required

    def _determine_initial_risk_level(self, score: int) -> str:
        """Determine risk level based on initial score"""
        if score <= self.risk_thresholds['low']['max_score']:
            return 'low'
        elif score <= self.risk_thresholds['medium']['max_score']:
            return 'medium'
        else:
            return 'high'

    def calculate_overall_risk(self, initial_scores: Dict[str, str], 
                             monitoring_scores: Dict[str, int] = None) -> Dict[str, Any]:
        """Calculate comprehensive risk assessment"""
        
        # Calculate initial risk
        initial_score, initial_risk_level, blocking_issues = self.calculate_initial_risk_score(initial_scores)
        
        # Get flat rate for initial risk level
        flat_rate = self.risk_thresholds[initial_risk_level]['flat_rate']
        
        # Calculate ongoing monitoring if provided
        ongoing_score = 0
        block_from_monitoring = False
        
        if monitoring_scores:
            ongoing_score, block_from_monitoring = self.calculate_ongoing_risk_score(monitoring_scores)
        
        # Calculate overall risk score
        overall_score = flat_rate + ongoing_score
        
        # Determine final recommendation
        recommendation = self._get_recommendation(
            initial_risk_level, 
            blocking_issues, 
            block_from_monitoring, 
            overall_score
        )
        
        # Calculate ODD requirements
        odd_requirements = self._get_odd_requirements(initial_risk_level)
        
        return {
            'initial_score': initial_score,
            'initial_risk_level': initial_risk_level,
            'flat_rate': flat_rate,
            'ongoing_score': ongoing_score,
            'overall_score': overall_score,
            'blocking_issues': blocking_issues,
            'block_from_monitoring': block_from_monitoring,
            'recommendation': recommendation,
            'odd_requirements': odd_requirements,
            'assessment_date': datetime.now().isoformat()
        }

    def _get_recommendation(self, risk_level: str, blocking_issues: List[str], 
                          block_monitoring: bool, overall_score: int) -> Dict[str, Any]:
        """Generate recommendation based on risk assessment"""
        
        if blocking_issues or block_monitoring or overall_score >= 25:
            return {
                'action': 'REJECT/BLOCK',
                'reason': 'High risk factors present',
                'details': blocking_issues if blocking_issues else ['Monitoring threshold exceeded']
            }
        
        if risk_level == 'high':
            return {
                'action': 'ENHANCED_DUE_DILIGENCE',
                'reason': 'High risk profile requires additional scrutiny',
                'details': ['Comprehensive documentation required', 'Frequent monitoring needed']
            }
        elif risk_level == 'medium':
            return {
                'action': 'STANDARD_DUE_DILIGENCE',
                'reason': 'Medium risk profile',
                'details': ['Standard documentation required', 'Regular monitoring']
            }
        else:
            return {
                'action': 'SIMPLIFIED_DUE_DILIGENCE',
                'reason': 'Low risk profile',
                'details': ['Basic documentation sufficient', 'Routine monitoring']
            }

    def _get_odd_requirements(self, risk_level: str) -> Dict[str, Any]:
        """Get ODD (Ongoing Due Diligence) requirements based on risk level"""
        
        odd_schedules = {
            'low': {'service_agreement': '3 years', 'odd_frequency': '3 years'},
            'medium': {'service_agreement': '2 years', 'odd_frequency': '2 years'},
            'high': {'service_agreement': '1 year', 'odd_frequency': '1 year'}
        }
        
        return odd_schedules[risk_level]

    def generate_report(self, assessment_result: Dict[str, Any], 
                       client_name: str = "Unknown Client") -> str:
        """Generate a comprehensive assessment report"""
        
        report = f"""
================================================================================
                          KYB RISK ASSESSMENT REPORT
================================================================================

Client: {client_name}
Assessment Date: {assessment_result['assessment_date']}

RISK SUMMARY
============
Initial Risk Score: {assessment_result['initial_score']}
Initial Risk Level: {assessment_result['initial_risk_level'].upper()}
Flat Rate: {assessment_result['flat_rate']}
Ongoing Monitoring Score: {assessment_result['ongoing_score']}
Overall Risk Score: {assessment_result['overall_score']}

RECOMMENDATION
==============
Action: {assessment_result['recommendation']['action']}
Reason: {assessment_result['recommendation']['reason']}

Details:
"""
        for detail in assessment_result['recommendation']['details']:
            report += f"  • {detail}\n"

        if assessment_result['blocking_issues']:
            report += "\nBLOCKING ISSUES IDENTIFIED:\n"
            for issue in assessment_result['blocking_issues']:
                report += f"  ⚠️  {issue}\n"

        if assessment_result['block_from_monitoring']:
            report += "\n⚠️  MONITORING THRESHOLD EXCEEDED - IMMEDIATE BLOCKING REQUIRED\n"

        report += f"""
ODD REQUIREMENTS
================
Service Agreement Duration: {assessment_result['odd_requirements']['service_agreement']}
ODD Review Frequency: {assessment_result['odd_requirements']['odd_frequency']}

================================================================================
"""
        return report

def interactive_assessment():
    """Interactive assessment tool"""
    calculator = KYBRiskCalculator()
    
    print("KYB Risk Assessment Calculator")
    print("=" * 50)
    
    # Collect initial risk scores
    print("\nINITIAL RISK ASSESSMENT")
    print("-" * 30)
    
    initial_scores = {}
    
    for criterion_key, criterion_info in calculator.initial_criteria.items():
        print(f"\n{criterion_info['name']}:")
        print("1. Low Risk")
        print("2. Medium Risk") 
        print("3. High Risk")
        
        while True:
            try:
                choice = int(input("Select risk level (1-3): "))
                if choice in [1, 2, 3]:
                    risk_levels = {1: 'low', 2: 'medium', 3: 'high'}
                    initial_scores[criterion_key] = risk_levels[choice]
                    break
                else:
                    print("Please enter 1, 2, or 3")
            except ValueError:
                print("Please enter a valid number")
    
    # Ask for ongoing monitoring data
    print("\nONGOING MONITORING (Optional)")
    print("-" * 30)
    
    include_monitoring = input("Include ongoing monitoring data? (y/n): ").lower() == 'y'
    monitoring_scores = {}
    
    if include_monitoring:
        for criterion_key, criterion_info in calculator.ongoing_criteria.items():
            while True:
                try:
                    count = int(input(f"{criterion_info['name']} - Enter count: "))
                    if count >= 0:
                        monitoring_scores[criterion_key] = count
                        break
                    else:
                        print("Please enter a non-negative number")
                except ValueError:
                    print("Please enter a valid number")
    
    # Calculate and display results
    client_name = input("\nClient name (optional): ") or "Unknown Client"
    
    result = calculator.calculate_overall_risk(initial_scores, monitoring_scores if include_monitoring else None)
    report = calculator.generate_report(result, client_name)
    
    print("\n" + report)
    
    # Save report option
    save_report = input("Save report to file? (y/n): ").lower() == 'y'
    if save_report:
        filename = f"kyb_assessment_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w') as f:
            f.write(report)
        print(f"Report saved to: {filename}")

def example_assessment():
    """Example assessment for demonstration"""
    calculator = KYBRiskCalculator()
    
    # Example high-risk scenario
    high_risk_scores = {
        'jurisdiction_company': 'high',
        'director_ubo_citizenship': 'high', 
        'company_age': 'high',
        'legal_structure_aml': 'high',
        'licensing_status': 'high',
        'delivery_channel': 'medium',
        'product_data': 'medium',
        'osint_pep_sanctions': 'high',
        'trade_volume': 'high',
        'sow_wallet_data': 'high'
    }
    
    monitoring_scores = {
        'fraud_kyt_alerts': 5,
        'trade_volume_controls': 3,
        'pep_sanctions_odd': 2
    }
    
    result = calculator.calculate_overall_risk(high_risk_scores, monitoring_scores)
    report = calculator.generate_report(result, "Example High-Risk Client")
    
    print("EXAMPLE HIGH-RISK ASSESSMENT:")
    print(report)
    
    # Example low-risk scenario
    low_risk_scores = {
        'jurisdiction_company': 'low',
        'director_ubo_citizenship': 'low',
        'company_age': 'low', 
        'legal_structure_aml': 'low',
        'licensing_status': 'low',
        'delivery_channel': 'low',
        'product_data': 'low',
        'osint_pep_sanctions': 'low',
        'trade_volume': 'low',
        'sow_wallet_data': 'low'
    }
    
    result_low = calculator.calculate_overall_risk(low_risk_scores)
    report_low = calculator.generate_report(result_low, "Example Low-Risk Client")
    
    print("\nEXAMPLE LOW-RISK ASSESSMENT:")
    print(report_low)

if __name__ == "__main__":
    print("KYB Risk Matrix Calculator")
    print("1. Interactive Assessment")
    print("2. Run Examples")
    print("3. Exit")
    
    choice = input("\nSelect option (1-3): ")
    
    if choice == "1":
        interactive_assessment()
    elif choice == "2":
        example_assessment()
    else:
        print("Goodbye!")
