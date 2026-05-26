def ensemble_vote(votes, weights):
    scores = {"YES": 0.0, "NO": 0.0, "UNKNOWN": 0.0}
    reasons = []

    for vote in votes:
        weight = weights.get(vote.agent, 1.0)
        scores[vote.decision] += vote.confidence * weight
        reasons.append(f"{vote.agent}: {vote.reason}")

    decision = max(scores, key=scores.get)
    total = sum(scores.values()) or 1.0
    confidence = scores[decision] / total

    return {
        "decision": decision,
        "confidence": confidence,
        "reason": " | ".join(reasons)
    }
