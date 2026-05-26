from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class AgentVote:
    agent: str
    decision: str
    confidence: float
    reason: str


class BaseAgent(ABC):
    def __init__(self, name: str, weight: float = 1.0):
        self.name = name
        self.weight = weight

    @abstractmethod
    def predict(self, topic: str, domain: str) -> AgentVote:
        pass
