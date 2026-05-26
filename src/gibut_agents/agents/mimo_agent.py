from .base import BaseAgent, AgentVote
from ..models.mimo import MimoBaseModel


class MimoAgent(BaseAgent):
    def __init__(self, name: str, weight: float = 1.0):
        super().__init__(name=name, weight=weight)
        self.model = MimoBaseModel()

    def predict(self, topic: str, domain: str) -> AgentVote:
        prompt = (
            f"Domain: {domain}\n"
            f"Task: Generate a prediction for the following topic.\n"
            f"Topic: {topic}\n"
            f"Output: YES, NO, or UNKNOWN."
        )
        result = self.model.analyze(prompt=prompt, domain=domain)

        return AgentVote(
            agent=self.name,
            decision=result.label,
            confidence=result.confidence,
            reason=f"{result.reasoning} Model: {self.model.model_name}."
        )
