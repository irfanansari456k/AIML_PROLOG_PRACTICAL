# Practical 29: Confusion Matrix and Accuracy
# TP=True Positive, TN=True Negative, FP=False Positive, FN=False Negative

TP = int(input("Enter True Positives (TP): "))
TN = int(input("Enter True Negatives (TN): "))
FP = int(input("Enter False Positives (FP): "))
FN = int(input("Enter False Negatives (FN): "))

total = TP + TN + FP + FN
if min(TP, TN, FP, FN) < 0 or total == 0:
    print("Enter non-negative values and ensure total is greater than zero.")
else:
    accuracy = (TP + TN) / total
    print("Confusion Matrix:")
    print(f"TP={TP}, FN={FN}")
    print(f"FP={FP}, TN={TN}")
    print("Accuracy =", round(accuracy * 100, 2), "%")
