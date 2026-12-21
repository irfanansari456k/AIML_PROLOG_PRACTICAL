# Practical 27: Student Exam Performance Prediction
# Simple rule-based prediction using attendance and internal marks.

def predict_result(attendance, internal_marks):
    if attendance >= 75 and internal_marks >= 20:
        return "Likely to Pass"
    elif attendance >= 60 and internal_marks >= 15:
        return "Needs Improvement"
    else:
        return "At Risk of Failing"

attendance = float(input("Enter attendance percentage: "))
marks = float(input("Enter internal marks (out of 30): "))

if not 0 <= attendance <= 100 or not 0 <= marks <= 30:
    print("Invalid input. Check the allowed ranges.")
else:
    print("Predicted outcome:", predict_result(attendance, marks))
