def decide(risk_score: float):
    if risk_score >= 0.8:
        return "ABSTAIN"
    elif risk_score >= 0.4:
        return "RETRY"
    else:
        return "PROCEED"
