LIKELIHOOD = {"low": 0.1, "medium": 0.4, "high": 0.8}
SEVERITY = {"low": 0.2, "medium": 0.5, "high": 1.0}
DETECTABILITY = {"easy": 0.3, "hard": 1.0}

def estimate_risk(failures: list) -> float:
    total_risk = 0.0

    for f in failures:
        l = LIKELIHOOD.get(f["likelihood"], 0.4)
        s = SEVERITY.get(f["severity"], 0.5)
        d = DETECTABILITY.get(f["detectability"], 1.0)

        total_risk += l * s * d

    # Normalize
    return min(total_risk, 1.0)
