# Practical 30: Rule-Based Loan Approval Classifier
# Evaluates predictions using precision, recall, and F1-score.

try:
    from sklearn.metrics import precision_score, recall_score, f1_score
except ImportError:
    print("Install scikit-learn using: python -m pip install scikit-learn")
    raise SystemExit

# Example dataset: 1 = approved, 0 = not approved
# Features are illustrative: [monthly_income_in_thousands, credit_score]
X = [
    [25, 580], [30, 610], [45, 680], [60, 720],
    [20, 540], [55, 700], [35, 650], [18, 500]
]
actual = [0, 0, 1, 1, 0, 1, 1, 0]

def predict_loan(income, credit_score):
    # Simple demonstration rule, not a real lending decision.
    return 1 if income >= 35 and credit_score >= 650 else 0

predicted = [predict_loan(income, score) for income, score in X]

print("Actual labels:   ", actual)
print("Predicted labels:", predicted)
print("Precision:", round(precision_score(actual, predicted, zero_division=0), 2))
print("Recall:   ", round(recall_score(actual, predicted, zero_division=0), 2))
print("F1-score: ", round(f1_score(actual, predicted, zero_division=0), 2))
