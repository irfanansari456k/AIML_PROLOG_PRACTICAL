# Practical 18: Rule-Based Expert System for Fault Diagnosis
# AIM: Diagnose common car problems using IF-THEN rules.

def diagnose(symptoms):
    symptoms = {s.lower() for s in symptoms}

    if "engine does not start" in symptoms and "lights are dim" in symptoms:
        return "Possible fault: Weak or discharged battery."
    elif "engine does not start" in symptoms and "clicking sound" in symptoms:
        return "Possible fault: Battery or starter motor issue."
    elif "engine overheats" in symptoms:
        return "Possible fault: Cooling system problem."
    elif "engine makes noise" in symptoms:
        return "Possible fault: Engine or lubrication problem."
    elif "poor fuel efficiency" in symptoms:
        return "Possible fault: Air filter, tyre pressure, or fuel system issue."
    else:
        return "Fault not identified. Consult a qualified mechanic."

print("CAR FAULT DIAGNOSIS EXPERT SYSTEM")
print("Enter symptoms separated by commas.")
print("Examples: engine does not start, lights are dim")
entered = input("Symptoms: ")
symptoms = [item.strip() for item in entered.split(",") if item.strip()]
print(diagnose(symptoms))
