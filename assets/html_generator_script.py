#!/usr/bin/env python3
"""
KYB Risk Calculator - HTML Generator Script
Creates a standalone HTML file that teammates can use to test the calculator
"""

import os
from datetime import datetime

def generate_html_calculator():
    """Generate complete HTML file with embedded KYB Risk Calculator"""
    
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KYB Risk Assessment Calculator</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }

        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            max-width: 1000px;
            width: 100%;
            overflow: hidden;
        }

        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }

        .header h1 {
            font-size: 2.2em;
            margin-bottom: 10px;
            font-weight: 300;
        }

        .header p {
            opacity: 0.9;
            font-size: 1.1em;
        }

        .main-content {
            padding: 40px;
        }

        .assessment-form {
            display: grid;
            gap: 25px;
        }

        .criterion {
            background: #f8f9ff;
            border-radius: 15px;
            padding: 25px;
            border: 1px solid #e2e8f0;
            transition: all 0.3s ease;
        }

        .criterion:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }

        .criterion.blocking {
            border-left: 5px solid #ef4444;
            background: #fef2f2;
        }

        .criterion-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }

        .criterion-title {
            font-size: 1.1em;
            font-weight: 600;
            color: #1e293b;
        }

        .blocking-badge {
            background: #ef4444;
            color: white;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: 500;
        }

        .risk-options {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
        }

        .risk-option {
            position: relative;
        }

        .risk-option input[type="radio"] {
            display: none;
        }

        .risk-option label {
            display: block;
            padding: 12px 20px;
            border: 2px solid #e2e8f0;
            border-radius: 10px;
            cursor: pointer;
            text-align: center;
            transition: all 0.3s ease;
            font-weight: 500;
        }

        .risk-option label:hover {
            border-color: #667eea;
            transform: translateY(-1px);
        }

        .risk-option input[type="radio"]:checked + label {
            border-color: #667eea;
            background: #667eea;
            color: white;
        }

        .low-risk label { border-color: #10b981; }
        .low-risk input:checked + label { background: #10b981; border-color: #10b981; }

        .medium-risk label { border-color: #f59e0b; }
        .medium-risk input:checked + label { background: #f59e0b; border-color: #f59e0b; }

        .high-risk label { border-color: #ef4444; }
        .high-risk input:checked + label { background: #ef4444; border-color: #ef4444; }

        .monitoring-section {
            background: #f1f5f9;
            border-radius: 15px;
            padding: 25px;
            margin-top: 30px;
        }

        .monitoring-header {
            font-size: 1.3em;
            font-weight: 600;
            color: #1e293b;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .monitoring-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
        }

        .monitoring-item {
            background: white;
            padding: 20px;
            border-radius: 10px;
            border: 1px solid #e2e8f0;
        }

        .monitoring-item label {
            display: block;
            font-weight: 500;
            color: #374151;
            margin-bottom: 8px;
        }

        .monitoring-item input[type="number"] {
            width: 100%;
            padding: 10px;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            font-size: 1em;
            transition: border-color 0.3s ease;
        }

        .monitoring-item input[type="number"]:focus {
            outline: none;
            border-color: #667eea;
        }

        .weight-info {
            font-size: 0.9em;
            color: #6b7280;
            margin-top: 5px;
        }

        .calculate-btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px 40px;
            border: none;
            border-radius: 12px;
            font-size: 1.1em;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            margin: 30px auto;
            display: block;
            min-width: 200px;
        }

        .calculate-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.4);
        }

        .calculate-btn:active {
            transform: translateY(0);
        }

        .results {
            display: none;
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-top: 30px;
            border: 1px solid #e2e8f0;
        }

        .results.show {
            display: block;
            animation: slideIn 0.5s ease;
        }

        @keyframes slideIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }

        .results-header {
            text-align: center;
            margin-bottom: 30px;
        }

        .results-title {
            font-size: 1.8em;
            color: #1e293b;
            margin-bottom: 10px;
        }

        .risk-score {
            font-size: 3em;
            font-weight: bold;
            margin: 10px 0;
        }

        .risk-level {
            padding: 8px 20px;
            border-radius: 25px;
            font-weight: 600;
            font-size: 1.1em;
            display: inline-block;
            margin-bottom: 20px;
        }

        .risk-low { background: #dcfce7; color: #166534; }
        .risk-medium { background: #fef3c7; color: #92400e; }
        .risk-high { background: #fee2e2; color: #991b1b; }

        .results-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .result-card {
            background: #f8f9ff;
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            border: 1px solid #e2e8f0;
        }

        .result-card h3 {
            color: #1e293b;
            margin-bottom: 10px;
        }

        .result-value {
            font-size: 1.5em;
            font-weight: bold;
            color: #667eea;
        }

        .recommendation {
            background: #f1f5f9;
            padding: 25px;
            border-radius: 12px;
            margin-bottom: 20px;
        }

        .recommendation h3 {
            color: #1e293b;
            margin-bottom: 15px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .recommendation ul {
            list-style: none;
            padding-left: 0;
        }

        .recommendation li {
            padding: 5px 0;
            color: #374151;
        }

        .recommendation li:before {
            content: "•";
            color: #667eea;
            font-weight: bold;
            display: inline-block;
            width: 1em;
        }

        .warning {
            background: #fef2f2;
            border: 1px solid #fecaca;
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 20px;
        }

        .warning h4 {
            color: #991b1b;
            margin-bottom: 10px;
        }

        .warning ul {
            color: #7f1d1d;
            margin-left: 20px;
        }

        .export-buttons {
            display: flex;
            gap: 15px;
            justify-content: center;
            margin-top: 20px;
        }

        .export-btn {
            padding: 10px 25px;
            border: 1px solid #667eea;
            background: white;
            color: #667eea;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 500;
            transition: all 0.3s ease;
        }

        .export-btn:hover {
            background: #667eea;
            color: white;
        }

        .client-info {
            background: #f8f9ff;
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 30px;
        }

        .client-info input {
            width: 100%;
            padding: 10px;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            font-size: 1em;
            margin-bottom: 10px;
        }

        .progress-bar {
            width: 100%;
            height: 8px;
            background: #e2e8f0;
            border-radius: 4px;
            margin-bottom: 20px;
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #10b981, #667eea);
            width: 0%;
            transition: width 0.3s ease;
        }

        .generated-info {
            background: #e0f2fe;
            border: 1px solid #0288d1;
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 20px;
            text-align: center;
        }

        .generated-info h4 {
            color: #0277bd;
            margin-bottom: 10px;
        }

        @media (max-width: 768px) {
            .container {
                margin: 10px;
                border-radius: 10px;
            }

            .main-content {
                padding: 20px;
            }

            .risk-options {
                grid-template-columns: 1fr;
            }

            .results-grid {
                grid-template-columns: 1fr;
            }
        }

        @media print {
            body {
                background: white;
                padding: 0;
            }
            
            .container {
                box-shadow: none;
                border-radius: 0;
            }
            
            .export-buttons {
                display: none;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>KYB Risk Assessment Calculator</h1>
            <p>Comprehensive Know Your Business risk evaluation tool</p>
        </div>

        <div class="main-content">
            <div class="generated-info">
                <h4>📋 Generated HTML Calculator</h4>
                <p>This file was automatically generated on <strong>''' + datetime.now().strftime('%B %d, %Y at %H:%M') + '''</strong></p>
                <p>Share this file with teammates - they can open it in any web browser!</p>
            </div>

            <div class="client-info">
                <h3 style="margin-bottom: 15px; color: #1e293b;">Client Information</h3>
                <input type="text" id="clientName" placeholder="Client/Company Name" />
                <input type="text" id="assessmentBy" placeholder="Assessment conducted by" />
            </div>

            <div class="progress-bar">
                <div class="progress-fill" id="progressFill"></div>
            </div>

            <form class="assessment-form" id="assessmentForm">
                <h2 style="color: #1e293b; margin-bottom: 20px;">Risk Assessment</h2>
            </form>

            <!-- Ongoing Monitoring Section - DEACTIVATED (keep for future integration)
            <div class="monitoring-section">
                <h3 class="monitoring-header">
                    <span>📊</span>
                    Ongoing Monitoring (Optional)
                </h3>
                <div class="monitoring-grid">
                    <div class="monitoring-item">
                        <label for="fraudAlerts">Fraud/KYT Alerts Generated</label>
                        <input type="number" id="fraudAlerts" min="0" value="0" />
                        <div class="weight-info">Weight: 1x per alert</div>
                    </div>
                    <div class="monitoring-item">
                        <label for="volumeControls">Trade Volume Control Issues</label>
                        <input type="number" id="volumeControls" min="0" value="0" />
                        <div class="weight-info">Weight: 5x per issue</div>
                    </div>
                    <div class="monitoring-item">
                        <label for="pepSanctions">PEP/Sanctions/Legal Issues</label>
                        <input type="number" id="pepSanctions" min="0" value="0" />
                        <div class="weight-info">Weight: 5x per issue</div>
                    </div>
                </div>
            </div>
            -->

            <button type="button" class="calculate-btn" onclick="calculateRisk()">
                Calculate Risk Assessment
            </button>

            <div class="results" id="results">
            </div>
        </div>
    </div>

    <script>
        // KYB Risk Calculator Logic
        const criteria = {
            jurisdiction_company: {
                name: 'Jurisdiction of the Company',
                blocking: true,
                description: 'Based on incorporation documents and VQF jurisdictional risk table'
            },
            director_ubo_citizenship: {
                name: 'Director / UBO - Citizenship / POA',
                blocking: true,
                description: 'Based on passport/ID verification, POA documents, and jurisdictional risk'
            },
            company_age: {
                name: 'Age of the Company',
                blocking: false,
                description: 'Based on registry and incorporation documents'
            },
            legal_structure_aml: {
                name: 'Legal Structure & AML Status',
                blocking: true,
                description: 'Corporate structure complexity and AML compliance setup'
            },
            licensing_status: {
                name: 'Licensing Status',
                blocking: true,
                description: 'Proper regulatory licenses and authorizations'
            },
            delivery_channel: {
                name: 'Delivery Channel Data/Content',
                blocking: false,
                description: 'Website, application security, and delivery methods'
            },
            product_data: {
                name: 'Product Data',
                blocking: false,
                description: 'Product compatibility with ramp and legal requirements'
            },
            osint_pep_sanctions: {
                name: 'OSINT & PEP/Sanctions/Adverse Media',
                blocking: false,
                description: 'Open source intelligence and sanctions screening'
            },
            trade_volume: {
                name: 'Expected Trade Volume',
                blocking: false,
                description: 'Annual trading volume expectations and projections'
            },
            sow_wallet_data: {
                name: 'SOW and Wallet Data',
                blocking: true,
                description: 'Source of wealth verification and wallet history'
            }
        };

        const riskDescriptions = {
            low: {
                jurisdiction_company: 'Low-risk jurisdiction',
                director_ubo_citizenship: 'Low-risk citizenship, valid POA',
                company_age: 'More than 2 years',
                legal_structure_aml: 'Simple 1-tier, proper AML',
                licensing_status: 'Proper license',
                delivery_channel: 'No risks identified',
                product_data: 'No risks identified',
                osint_pep_sanctions: 'No risks identified',
                trade_volume: '0-150K USD per year',
                sow_wallet_data: 'No risks identified'
            },
            medium: {
                jurisdiction_company: 'Medium-risk jurisdiction',
                director_ubo_citizenship: 'Medium-risk citizenship, POA verified',
                company_age: '1 to 2 years',
                legal_structure_aml: 'Up to 2 tiers, limited AML',
                licensing_status: 'Formal license',
                delivery_channel: 'Minor issues identified',
                product_data: 'Minor issues identified',
                osint_pep_sanctions: 'Minor issues identified',
                trade_volume: '150K-200K USD per year',
                sow_wallet_data: 'Minor issues identified'
            },
            high: {
                jurisdiction_company: 'High-risk jurisdiction',
                director_ubo_citizenship: 'High-risk citizenship or POA issues',
                company_age: 'Less than 1 year',
                legal_structure_aml: 'Above 2-tier, no AML',
                licensing_status: 'No license',
                delivery_channel: 'Major issues identified',
                product_data: 'Major issues identified',
                osint_pep_sanctions: 'Major issues identified',
                trade_volume: 'Above 200K USD per year',
                sow_wallet_data: 'Major issues identified'
            }
        };

        function initializeForm() {
            const form = document.getElementById('assessmentForm');
            
            Object.entries(criteria).forEach(([key, info]) => {
                const criterionDiv = document.createElement('div');
                criterionDiv.className = `criterion ${info.blocking ? 'blocking' : ''}`;
                
                criterionDiv.innerHTML = `
                    <div class="criterion-header">
                        <div>
                            <div class="criterion-title">${info.name}</div>
                            <div style="font-size: 0.9em; color: #6b7280; margin-top: 5px;">${info.description}</div>
                        </div>
                        ${info.blocking ? '<span class="blocking-badge">Blocking</span>' : ''}
                    </div>
                    <div class="risk-options">
                        <div class="risk-option low-risk">
                            <input type="radio" id="${key}_low" name="${key}" value="low" onchange="updateProgress()">
                            <label for="${key}_low">
                                <strong>Low Risk</strong><br>
                                <small>${riskDescriptions.low[key]}</small>
                            </label>
                        </div>
                        <div class="risk-option medium-risk">
                            <input type="radio" id="${key}_medium" name="${key}" value="medium" onchange="updateProgress()">
                            <label for="${key}_medium">
                                <strong>Medium Risk</strong><br>
                                <small>${riskDescriptions.medium[key]}</small>
                            </label>
                        </div>
                        <div class="risk-option high-risk">
                            <input type="radio" id="${key}_high" name="${key}" value="high" onchange="updateProgress()">
                            <label for="${key}_high">
                                <strong>High Risk</strong><br>
                                <small>${riskDescriptions.high[key]}</small>
                            </label>
                        </div>
                    </div>
                `;
                
                form.appendChild(criterionDiv);
            });
        }

        function updateProgress() {
            const totalCriteria = Object.keys(criteria).length;
            const answeredCriteria = Object.keys(criteria).filter(key => 
                document.querySelector(`input[name="${key}"]:checked`)
            ).length;
            
            const progress = (answeredCriteria / totalCriteria) * 100;
            document.getElementById('progressFill').style.width = progress + '%';
        }

        function calculateRisk() {
            const scores = {};
            let allAnswered = true;
            
            Object.keys(criteria).forEach(key => {
                const selected = document.querySelector(`input[name="${key}"]:checked`);
                if (selected) {
                    scores[key] = selected.value;
                } else {
                    allAnswered = false;
                }
            });
            
            if (!allAnswered) {
                alert('Please answer all risk assessment criteria before calculating.');
                return;
            }
            
            let initialScore = 0;
            let blockingIssues = [];
            
            Object.entries(scores).forEach(([key, level]) => {
                const riskValues = { low: 1, medium: 2, high: 3 };
                initialScore += riskValues[level];
                
                if (criteria[key].blocking && level === 'high') {
                    blockingIssues.push(criteria[key].name);
                }
            });
            
            let riskLevel, flatRate;
            if (initialScore <= 10) {
                riskLevel = 'low';
                flatRate = 10;
            } else if (initialScore <= 16) {
                riskLevel = 'medium';
                flatRate = 11;
            } else {
                riskLevel = 'high';
                flatRate = 17;
            }
            
            // Ongoing Monitoring - DEACTIVATED (keep for future integration)
            // const fraudAlerts = parseInt(document.getElementById('fraudAlerts').value) || 0;
            // const volumeControls = parseInt(document.getElementById('volumeControls').value) || 0;
            // const pepSanctions = parseInt(document.getElementById('pepSanctions').value) || 0;
            // const ongoingScore = (fraudAlerts * 1) + (volumeControls * 5) + (pepSanctions * 5);
            // const monitoringBlock = (fraudAlerts * 1 >= 25) || (volumeControls * 5 >= 25) || (pepSanctions * 5 >= 25);

            const ongoingScore = 0;
            const monitoringBlock = false;
            const overallScore = flatRate + ongoingScore;
            
            let recommendation = getRecommendation(riskLevel, blockingIssues, monitoringBlock, overallScore);
            
            displayResults({
                initialScore,
                riskLevel,
                flatRate,
                ongoingScore,
                overallScore,
                blockingIssues,
                monitoringBlock,
                recommendation
            });
        }
        
        function getRecommendation(riskLevel, blockingIssues, monitoringBlock, overallScore) {
            if (blockingIssues.length > 0 || monitoringBlock || overallScore >= 25) {
                return {
                    action: 'REJECT/BLOCK',
                    reason: 'Critical risk factors present',
                    details: blockingIssues.length > 0 ? blockingIssues : ['Monitoring threshold exceeded'],
                    color: 'risk-high'
                };
            }
            
            if (riskLevel === 'high') {
                return {
                    action: 'ENHANCED DUE DILIGENCE',
                    reason: 'High risk profile requires additional scrutiny',
                    details: ['Comprehensive documentation required', 'Frequent monitoring needed', 'Senior approval required'],
                    color: 'risk-high'
                };
            } else if (riskLevel === 'medium') {
                return {
                    action: 'STANDARD DUE DILIGENCE',
                    reason: 'Medium risk profile',
                    details: ['Standard documentation required', 'Regular monitoring', 'Standard approval process'],
                    color: 'risk-medium'
                };
            } else {
                return {
                    action: 'SIMPLIFIED DUE DILIGENCE',
                    reason: 'Low risk profile',
                    details: ['Basic documentation sufficient', 'Routine monitoring', 'Streamlined approval'],
                    color: 'risk-low'
                };
            }
        }
        
        function displayResults(results) {
            const clientName = document.getElementById('clientName').value || 'Unknown Client';
            const assessmentBy = document.getElementById('assessmentBy').value || 'Anonymous';
            const assessmentDate = new Date().toLocaleDateString();
            
            const oddRequirements = {
                low: { agreement: '3 years', frequency: '3 years' },
                medium: { agreement: '2 years', frequency: '2 years' },
                high: { agreement: '1 year', frequency: '1 year' }
            };
            
            const resultsDiv = document.getElementById('results');
            resultsDiv.innerHTML = `
                <div class="results-header">
                    <div class="results-title">Risk Assessment Results</div>
                    <div style="color: #6b7280; margin-bottom: 20px;">
                        Client: <strong>${clientName}</strong> | 
                        Assessed by: <strong>${assessmentBy}</strong> | 
                        Date: <strong>${assessmentDate}</strong>
                    </div>
                    <div class="risk-score">${results.overallScore}</div>
                    <div class="risk-level ${results.recommendation.color}">${results.riskLevel.toUpperCase()} RISK</div>
                </div>

                <div class="results-grid">
                    <div class="result-card">
                        <h3>Initial Score</h3>
                        <div class="result-value">${results.initialScore}</div>
                    </div>
                    <div class="result-card">
                        <h3>Flat Rate</h3>
                        <div class="result-value">${results.flatRate}</div>
                    </div>
                    <div class="result-card">
                        <h3>Monitoring Score</h3>
                        <div class="result-value">${results.ongoingScore}</div>
                    </div>
                    <div class="result-card">
                        <h3>Overall Score</h3>
                        <div class="result-value">${results.overallScore}</div>
                    </div>
                </div>

                ${results.blockingIssues.length > 0 || results.monitoringBlock ? `
                <div class="warning">
                    <h4>⚠️ BLOCKING ISSUES IDENTIFIED</h4>
                    <ul>
                        ${results.blockingIssues.map(issue => `<li>High risk: ${issue}</li>`).join('')}
                        ${results.monitoringBlock ? '<li>Monitoring threshold exceeded - immediate blocking required</li>' : ''}
                    </ul>
                </div>
                ` : ''}

                <div class="recommendation">
                    <h3>
                        <span>${results.recommendation.action === 'REJECT/BLOCK' ? '🚫' : results.recommendation.action.includes('ENHANCED') ? '🔍' : results.recommendation.action.includes('STANDARD') ? '📋' : '✅'}</span>
                        Recommendation: ${results.recommendation.action}
                    </h3>
                    <p style="margin-bottom: 15px; color: #374151;"><strong>Reason:</strong> ${results.recommendation.reason}</p>
                    <ul>
                        ${results.recommendation.details.map(detail => `<li>${detail}</li>`).join('')}
                    </ul>
                </div>

                <div class="recommendation">
                    <h3>📅 ODD Requirements</h3>
                    <ul>
                        <li>Service Agreement Duration: ${oddRequirements[results.riskLevel].agreement}</li>
                        <li>ODD Review Frequency: ${oddRequirements[results.riskLevel].frequency}</li>
                    </ul>
                </div>

                <div class="export-buttons">
                    <button class="export-btn" onclick="window.print()">🖨️ Print Results</button>
                    <button class="export-btn" onclick="exportToJSON()">💾 Export JSON</button>
                    <button class="export-btn" onclick="copyResults()">📋 Copy Results</button>
                </div>
            `;
            
            resultsDiv.classList.add('show');
            resultsDiv.scrollIntoView({ behavior: 'smooth' });
        }

        function exportToJSON() {
            const results = collectAllData();
            const dataStr = JSON.stringify(results, null, 2);
            const dataUri = 'data:application/json;charset=utf-8,'+ encodeURIComponent(dataStr);
            
            const exportFileDefaultName = `kyb_assessment_${new Date().toISOString().split('T')[0]}.json`;
            
            const linkElement = document.createElement('a');
            linkElement.setAttribute('href', dataUri);
            linkElement.setAttribute('download', exportFileDefaultName);
            linkElement.click();
        }

        function copyResults() {
            const results = collectAllData();
            const textResults = JSON.stringify(results, null, 2);
            
            if (navigator.clipboard) {
                navigator.clipboard.writeText(textResults).then(() => {
                    alert('Results copied to clipboard!');
                });
            } else {
                // Fallback for older browsers
                const textArea = document.createElement('textarea');
                textArea.value = textResults;
                document.body.appendChild(textArea);
                textArea.select();
                document.execCommand('copy');
                document.body.removeChild(textArea);
                alert('Results copied to clipboard!');
            }
        }

        function collectAllData() {
            const scores = {};
            Object.keys(criteria).forEach(key => {
                const selected = document.querySelector(`input[name="${key}"]:checked`);
                if (selected) {
                    scores[key] = selected.value;
                }
            });

            return {
                client_name: document.getElementById('clientName').value,
                assessment_by: document.getElementById('assessmentBy').value,
                assessment_date: new Date().toISOString(),
                initial_scores: scores,
                monitoring_scores: {
                    fraud_alerts: parseInt(document.getElementById('fraudAlerts').value) || 0,
                    volume_controls: parseInt(document.getElementById('volumeControls').value) || 0,
                    pep_sanctions: parseInt(document.getElementById('pepSanctions').value) || 0
                }
            };
        }

        // Initialize the application
        document.addEventListener('DOMContentLoaded', function() {
            initializeForm();
        });
    </script>
</body>
</html>'''

    return html_content

def main():
    """Main function to generate HTML file"""
    print("🏗️  KYB Risk Calculator - HTML Generator")
    print("=" * 50)
    
    # Generate HTML content
    print("📝 Generating HTML content...")
    html_content = generate_html_calculator()
    
    # Create filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"kyb_calculator_{timestamp}.html"
    
    # Write HTML file
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ Successfully created: {filename}")
        print(f"📁 File size: {os.path.getsize(filename):,} bytes")
        print()
        
        # Display instructions
        print("🚀 USAGE INSTRUCTIONS")
        print("=" * 50)
        print("1. Share the HTML file with your teammates")
        print("2. They can double-click it to open in any web browser")
        print("3. Works completely offline - no internet required!")
        print("4. All KYB risk assessment features included")
        print()
        
        print("✨ FEATURES INCLUDED:")
        print("• Complete 10-criteria risk assessment")
        print("• Automatic blocking logic for high-risk factors")
        print("• Ongoing monitoring calculations")
        print("• Professional recommendations and ODD requirements")
        print("• Export to JSON and print functionality")
        print("• Responsive design works on desktop and mobile")
        print("• Progress tracking and client information")
        print()
        
        # Show file location
        current_dir = os.getcwd()
        full_path = os.path.join(current_dir, filename)
        print(f"📍 Full path: {full_path}")
        print()
        
        # Option to create a simple version
        create_simple = input("Create a simplified version with fewer features? (y/n): ").lower().strip()
        
        if create_simple == 'y':
            simple_filename = f"kyb_calculator_simple_{timestamp}.html"
            simple_html = create_simple_version()
            
            with open(simple_filename, 'w', encoding='utf-8') as f:
                f.write(simple_html)
            
            print(f"✅ Also created simplified version: {simple_filename}")
            print("   (Smaller file, essential features only)")
        
        print()
        print("🎉 HTML calculator files ready for distribution!")
        
    except Exception as e:
        print(f"❌ Error creating HTML file: {str(e)}")
        return False
    
    return True

def create_simple_version():
    """Create a simplified version with essential features only"""
    simple_html = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KYB Risk Calculator - Simple</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        .criterion { background: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 8px; }
        .blocking { border-left: 4px solid #ff4444; }
        .risk-options { display: flex; gap: 10px; margin-top: 10px; }
        .risk-options label { padding: 8px 15px; border: 1px solid #ddd; cursor: pointer; border-radius: 4px; }
        .risk-options input:checked + label { background: #4CAF50; color: white; }
        .calculate-btn { background: #2196F3; color: white; padding: 12px 24px; border: none; border-radius: 4px; font-size: 16px; cursor: pointer; margin-top: 20px; }
        .results { background: #e8f5e8; padding: 20px; margin-top: 20px; border-radius: 8px; display: none; }
        .warning { background: #ffebee; border: 1px solid #ffcdd2; padding: 15px; margin: 10px 0; border-radius: 4px; }
    </style>
</head>
<body>
    <h1>KYB Risk Assessment - Simple Calculator</h1>
    <div id="criteria"></div>
    <button class="calculate-btn" onclick="calculate()">Calculate Risk</button>
    <div id="results" class="results"></div>

    <script>
        const criteria = [
            {id: 'jurisdiction', name: 'Jurisdiction of Company', blocking: true},
            {id: 'citizenship', name: 'Director/UBO Citizenship', blocking: true},
            {id: 'age', name: 'Company Age', blocking: false},
            {id: 'structure', name: 'Legal Structure & AML', blocking: true},
            {id: 'licensing', name: 'Licensing Status', blocking: true},
            {id: 'delivery', name: 'Delivery Channel', blocking: false},
            {id: 'product', name: 'Product Data', blocking: false},
            {id: 'osint', name: 'OSINT & PEP/Sanctions', blocking: false},
            {id: 'volume', name: 'Trade Volume', blocking: false},
            {id: 'sow', name: 'SOW & Wallet Data', blocking: true}
        ];

        function init() {
            const div = document.getElementById('criteria');
            criteria.forEach(c => {
                div.innerHTML += `
                    <div class="criterion ${c.blocking ? 'blocking' : ''}">
                        <strong>${c.name}</strong> ${c.blocking ? '(BLOCKING)' : ''}
                        <div class="risk-options">
                            <input type="radio" name="${c.id}" value="1" id="${c.id}_low">
                            <label for="${c.id}_low">Low</label>
                            <input type="radio" name="${c.id}" value="2" id="${c.id}_med">
                            <label for="${c.id}_med">Medium</label>
                            <input type="radio" name="${c.id}" value="3" id="${c.id}_high">
                            <label for="${c.id}_high">High</label>
                        </div>
                    </div>
                `;
            });
        }

        function calculate() {
            let score = 0;
            let blocking = [];
            let complete = true;

            criteria.forEach(c => {
                const selected = document.querySelector(`input[name="${c.id}"]:checked`);
                if (!selected) {
                    complete = false;
                    return;
                }
                const value = parseInt(selected.value);
                score += value;
                if (c.blocking && value === 3) {
                    blocking.push(c.name);
                }
            });

            if (!complete) {
                alert('Please answer all criteria');
                return;
            }

            let level = score <= 10 ? 'LOW' : score <= 16 ? 'MEDIUM' : 'HIGH';
            let flatRate = score <= 10 ? 10 : score <= 16 ? 11 : 17;

            document.getElementById('results').style.display = 'block';
            document.getElementById('results').innerHTML = `
                <h3>Results: ${level} RISK</h3>
                <p>Initial Score: ${score} | Flat Rate: ${flatRate}</p>
                ${blocking.length ? `<div class="warning"><strong>BLOCKING ISSUES:</strong><br>${blocking.join(', ')}</div>` : ''}
                <p><strong>Recommendation:</strong> ${
                    blocking.length || score >= 25 ? 'REJECT/BLOCK' :
                    level === 'HIGH' ? 'Enhanced Due Diligence' :
                    level === 'MEDIUM' ? 'Standard Due Diligence' : 'Simplified Due Diligence'
                }</p>
            `;
        }

        init();
    </script>
</body>
</html>'''
    return simple_html

if __name__ == "__main__":
    main()
