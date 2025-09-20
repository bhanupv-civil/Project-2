import numpy as np

def lane_change_acceptance_probability(lead_gap, lag_gap):
    beta_0 = -31.3531
    beta_1 = 2.0186
    beta_2 = 1.5265

    exponent = -(beta_0 + beta_1 * lead_gap + beta_2 * lag_gap)
    probability = 1 / (1 + np.exp(exponent))
    return probability

# Interactive input
lead = float(input("Enter lead gap (seconds): "))
lag = float(input("Enter lag gap (seconds): "))

prob = lane_change_acceptance_probability(lead, lag)
print(f"Probability of accepting the gap: {prob:.4f}")
