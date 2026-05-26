from .base import BaseAgent, AgentVote


class SkepticAgent(BaseAgent):
    def predict(self, topic: str, domain: str) -> AgentVote:
        risky_words = ["guaranteed", "100%", "moon", "get rich quick", "presale", "scam", "rug"]
        risk = any(w in topic.lower() for w in risky_words)

        if risk:
            return AgentVote(
                self.name,
                "NO",
                0.82,
                "The topic contains hype or risk-related wording, so the skeptical agent rejects a bullish prediction."
            )

        return AgentVote(
            self.name,
            "NO",
            0.58,
            "There is not enough evidence for a strong positive prediction, so the skeptical agent remains conservative."
        )
