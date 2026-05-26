import json
from pathlib import Path

from ..agents.crypto import CryptoAgent
from ..agents.skeptic import SkepticAgent
from ..agents.news import NewsAgent
from ..agents.mimo_agent import MimoAgent
from ..memory.sqlite_store import SQLiteStore
from ..swarm.ensemble import ensemble_vote


AGENT_TYPES = {
    "mimo": MimoAgent,
    "crypto": CryptoAgent,
    "skeptic": SkepticAgent,
    "news": NewsAgent,
}


class GibutEngine:
    def __init__(self, agents, weights, store=None):
        self.agents = agents
        self.weights = weights
        self.store = store or SQLiteStore("data/gibut.db")

    @classmethod
    def from_config(cls, config_path):
        config = json.loads(Path(config_path).read_text(encoding="utf-8"))
        agents = []
        weights = {}

        for item in config["agents"]:
            agent_cls = AGENT_TYPES[item["type"]]
            agent = agent_cls(name=item["name"], weight=item.get("weight", 1.0))
            agents.append(agent)
            weights[item["name"]] = item.get("weight", 1.0)

        return cls(agents=agents, weights=weights)

    def predict(self, topic, domain="general"):
        raw_votes = [agent.predict(topic, domain) for agent in self.agents]
        result = ensemble_vote(raw_votes, self.weights)

        votes = [
            {
                "agent": v.agent,
                "decision": v.decision,
                "confidence": v.confidence,
                "reason": v.reason,
            }
            for v in raw_votes
        ]

        prediction_id = self.store.save_prediction(
            topic=topic,
            domain=domain,
            decision=result["decision"],
            confidence=result["confidence"],
            reason=result["reason"],
            votes=votes,
        )

        return {
            "id": prediction_id,
            "topic": topic,
            "domain": domain,
            "decision": result["decision"],
            "confidence": result["confidence"],
            "reason": result["reason"],
            "votes": votes,
        }
