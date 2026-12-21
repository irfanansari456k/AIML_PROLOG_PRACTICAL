# Practical 20: Simple Bayesian Network (Burglary-Alarm example)
# This program calculates one joint probability from a small network.

# P(Burglary), P(Earthquake)
p_b = 0.001
p_e = 0.002

# Conditional probability table: P(Alarm | Burglary, Earthquake)
p_a_given = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

# Calculate P(Burglary=True, Earthquake=False, Alarm=True)
joint = p_b * (1 - p_e) * p_a_given[(True, False)]
print("P(Burglary, not Earthquake, Alarm) =", round(joint, 8))

# Calculate total probability of Alarm by summing all combinations.
p_alarm = 0
for burglary in (True, False):
    for earthquake in (True, False):
        pb = p_b if burglary else 1 - p_b
        pe = p_e if earthquake else 1 - p_e
        p_alarm += pb * pe * p_a_given[(burglary, earthquake)]

print("P(Alarm) =", round(p_alarm, 6))
