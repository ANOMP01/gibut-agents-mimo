import random
from .base import BaseAgent, AgentVote


class CryptoAgent(BaseAgent):
    def predict(self, topic: str, domain: str) -> AgentVote:
        keywords = ["btc", "eth", "airdrop", "agent", "ai", "token", "market", "crypto"]
        score = sum(1 for k in keywords if k in topic.lower())

        if score >= 2:
            decision = "YES"
            confidence = min(0.85, 0.55 + score * 0.08)
            reason = "The topic contains multiple crypto or narrative momentum signals."
        else:
            decision = random.choice(["YES", "NO"])
            confidence = 0.50
            reason = "Crypto-specific signals are not strong enough, so the prediction remains neutral."

        return AgentVote(self.name, decision, confidence, reason)
