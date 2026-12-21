# Practical 21: Uncertain Reasoning using Confidence Values
# Each rule gives a confidence value between 0 and 1.

rules = {
    "fever": ("Possible infection", 0.60),
    "cough": ("Possible infection", 0.50),
    "body pain": ("Possible infection", 0.40)
}

print("Enter observed symptoms separated by commas.")
observations = {x.strip().lower() for x in input("Symptoms: ").split(",")}

# Combine independent confidence values:
# combined = 1 - product(1 - each confidence)
matched = [confidence for symptom, (conclusion, confidence) in rules.items()
           if symptom in observations]

if matched:
    combined = 1
    for value in matched:
        combined *= (1 - value)
    combined = 1 - combined
    print("Conclusion: Possible infection")
    print("Combined confidence:", round(combined, 3))
    print("Confidence percentage:", round(combined * 100, 2), "%")
else:
    print("No rule matched the given observations.")
