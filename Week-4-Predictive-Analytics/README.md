# Predicting Employee Attrition
Week 4 task: HR Metrics and Predictive Analytics, using the fictional IBM HR Attrition sample.

Logistic regression, test ROC-AUC 0.79, recall 0.66, precision 0.38.

    pip install -r requirements.txt
    jupyter notebook HR_Attrition_Prediction.ipynb
    python predict.py emp_attrition.csv

Scores rank relative risk; they are not calibrated probabilities and must not be used to make decisions about individuals.

Data source: https://github.com/IBM/employee-attrition-aif360
