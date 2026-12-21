# Practical 19: Conditional and Posterior Probability using Bayes' Theorem
# Example diagnostic scenario.

def bayes_theorem(p_disease, p_positive_given_disease, p_positive_given_no_disease):
    p_no_disease = 1 - p_disease
    p_positive = (p_positive_given_disease * p_disease) + (
        p_positive_given_no_disease * p_no_disease
    )
    posterior = (p_positive_given_disease * p_disease) / p_positive
    return p_positive, posterior

# Example values (probabilities must be between 0 and 1)
prior = 0.01
sensitivity = 0.90
false_positive_rate = 0.05

evidence, posterior = bayes_theorem(prior, sensitivity, false_positive_rate)
print("Probability of a positive test:", round(evidence, 4))
print("Posterior probability of disease after a positive test:",
      round(posterior, 4))
print("Posterior percentage:", round(posterior * 100, 2), "%")
