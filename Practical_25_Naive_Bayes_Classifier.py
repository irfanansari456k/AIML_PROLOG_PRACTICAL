# Practical 25: Naive Bayes Classifier
# Uses a small built-in dataset and scikit-learn.

try:
    from sklearn.naive_bayes import GaussianNB
except ImportError:
    print("Install scikit-learn using: python -m pip install scikit-learn")
    raise SystemExit

# Features: [hours_studied, attendance_percentage]
X = [[1, 50], [2, 55], [3, 60], [6, 80], [7, 85], [8, 90]]
y = ["Fail", "Fail", "Fail", "Pass", "Pass", "Pass"]

model = GaussianNB()
model.fit(X, y)

sample = [[5, 75]]
prediction = model.predict(sample)[0]
print("Input [study hours, attendance]:", sample[0])
print("Predicted result:", prediction)
print("Class probabilities:", model.predict_proba(sample)[0])
