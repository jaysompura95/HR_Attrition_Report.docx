<div align="center">

# 🤖 Predicting Employee Attrition

**Which employees are at higher risk of leaving?**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)

</div>

## 🔗 Quick Links
📓 [Notebook](HR_Attrition_Prediction.ipynb) · 📄 [Report](HR_Attrition_Prediction_Report.docx) · 🐍 [Scoring script](predict.py) · 📊 [Week 3 Dashboard](../)

## 🎯 Overview
A Week 4 task on HR Metrics and Predictive Analytics, using the IBM HR Attrition sample (1,470 fictional employees, 16.1% left).

## ⚙️ Workflow
`Data checks` → `Feature preparation` → `80/20 split` → `5-fold tuning` → `Threshold selection` → `Test evaluation` → `Fairness check`

## 🏆 Model Comparison
| Model | CV ROC-AUC | Test ROC-AUC |
|---|---|---|
| **Logistic Regression** (selected) | **0.829** | **0.793** |
| Random Forest | 0.803 | 0.772 |
| Decision Tree | 0.734 | 0.697 |
| Baseline | 0.500 | 0.500 |

**Selected model on test data (threshold 0.51):** recall 0.66, precision 0.38, F1 0.48, accuracy 0.77.

## 📈 Evaluation
| ROC Curve | Confusion Matrix |
|---|---|
| ![ROC curve](roc.png) | ![Confusion matrix](confusion.png) |

| Precision-Recall | Feature Importance |
|---|---|
| ![Precision-recall curve](pr.png) | ![Feature importance](importance.png) |

## 🚀 Run Locally
```bash
pip install -r requirements.txt
jupyter notebook HR_Attrition_Prediction.ipynb
python predict.py emp_attrition.csv
```

## ⚠️ Responsible Use
- Age, gender and marital status are not model inputs.
- Recall is weak for the 46+ age group (only 9 leavers in the test set).
- Scores rank relative risk, are not calibrated probabilities, and should only guide supportive conversations.

Data source: [IBM employee attrition sample](https://github.com/IBM/employee-attrition-aif360)

## 👨‍💻 About Me
**Jay Sompura** | Aspiring Data Analyst · B.Sc. Data Science, Uttaranchal University

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://linkedin.com/in/jaysompura2007)
[![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)](https://github.com/jaysompura95)
