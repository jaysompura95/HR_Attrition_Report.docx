<div align="center">

# 📊 HR Attrition Dashboard

**Who is leaving, and where can HR act?**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)

</div>

![Dashboard preview](assets/dashboard.png)

## 🔗 Quick Links
📄 [Report](HR_Attrition_Report.docx) · 📊 [Dashboard file](HR_Attrition_Dashboard.html) · 🐍 [Python script](hr_dashboard.py) · 🗂️ [Dataset](emp_attrition.csv)

## 🎯 Overview
An interactive dashboard and written report on employee attrition, designed for HR readers with or without a technical background. Built for a Week 3 task on Data Visualization & Reporting.

## 🔍 Key Insights
| Group | Attrition rate |
|---|---|
| Whole company (237 of 1,470) | **16.1%** |
| Works overtime (10.4% without) | **30.5%** |
| First 0-2 years at the company | **29.8%** |
| Sales Representatives | **39.8%** |
| Entry-level staff working overtime | **52.6%** |

## 💡 Recommendations
1. Reduce overtime, starting with entry-level staff
2. Strengthen onboarding in the first two years
3. Review the Sales Representative role
4. Benchmark entry-level pay and pilot wider stock options
5. Run stay interviews and pulse surveys

## ✨ Features
- Department and gender filters
- KPI cards, hover details and table views
- Company-average reference line and small-group warnings

## 📁 Project Structure
| File | Description |
|---|---|
| `HR_Attrition_Dashboard.html` | Interactive dashboard (download and open in a browser) |
| `HR_Attrition_Report.docx` | Design choices, insights and recommendations |
| `hr_dashboard.py` | Script that builds the dashboard |
| `emp_attrition.csv` | Dataset |
| `requirements.txt` | Python dependencies |

## 🚀 Run Locally
```bash
pip install -r requirements.txt
python hr_dashboard.py
```

## ⚠️ Data Note
Uses the [IBM HR Analytics Attrition sample](https://github.com/IBM/employee-attrition-aif360), which is fictional and a single snapshot. Findings show association, not cause.

## 👨‍💻 About Me
**Jay Sompura** | Aspiring Data Analyst

B.Sc. Data Science student at Uttaranchal University, Dehradun (expected 2027). I work with Python, SQL, Power BI and Excel to turn raw data into clear, decision-ready insights.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://linkedin.com/in/jaysompura2007)
[![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)](https://github.com/jaysompura95)

### 🔗 More Projects
- [Visual Task Factory](https://github.com/jaysompura95/visual-task-factory) · [Live demo](https://visual-task-factory.onrender.com)
- [MandiMind AI](https://github.com/jaysompura95/mandimind-ai): crop price forecasting
- [Data Quality Framework](https://github.com/jaysompura95/data-quality-framework)
- [JanSetu AI](https://jansetu-ai-iru6e32b3grgzhbsnbmvxv.streamlit.app/): multilingual civic feedback prototype

## 🤖 Week 4: Predictive Analytics
[Attrition prediction model, notebook and report](Week-4-Predictive-Analytics/)
