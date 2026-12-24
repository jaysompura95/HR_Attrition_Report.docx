"""Score employees with the saved model. Usage: python predict.py employees.csv"""
import sys, joblib, pandas as pd
bundle = joblib.load("attrition_model.joblib")  # only load model files you trust
df = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "emp_attrition.csv")
score = bundle["model"].predict_proba(df[bundle["features"]])[:, 1]
out = pd.DataFrame({"EmployeeNumber": df.EmployeeNumber, "risk_score": score.round(3),
                    "flagged": score >= bundle["threshold"]}).sort_values("risk_score", ascending=False)
out.to_csv("risk_scores.csv", index=False)
print(out.head(10).to_string(index=False))
