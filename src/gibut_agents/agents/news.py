import random
from .base import BaseAgent, AgentVote


class NewsAgent(BaseAgent):
    def predict(self, topic: str, domain: str) -> AgentVote:
        # Prototype placeholder: this does not fetch real news yet.
        sentiment = random.choice(["positive", "neutral", "negative"])

        if sentiment == "positive":
            return AgentVote(self.name, "YES", 0.63, "Simulated news sentiment is positive.")
        if sentiment == "negative":
            return AgentVote(self.name, "NO", 0.63, "Simulated news sentiment is negative.")

        return AgentVote(self.name, "UNKNOWN", 0.45, "Simulated news sentiment is mixed.")
