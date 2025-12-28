# Simulated Google AutoML Tables Model
# No Vertex AI, No Billing

def analyze_risk(sleep, workload, screen, mood, attendance):
    score = 0

    if sleep < 6:
        score += 2
    if workload > 7:
        score += 2
    if screen > 6:
        score += 2
    if mood < 5:
        score += 2
    if attendance < 75:
        score += 2

    if score <= 3:
        return "Low"
    elif score <= 6:
        return "Medium"
    else:
        return "High"