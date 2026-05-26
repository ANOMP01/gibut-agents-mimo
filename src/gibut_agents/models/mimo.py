import hashlib
from dataclasses import dataclass


@dataclass
class MimoResponse:
    label: str
    confidence: float
    reasoning: str


class MimoBaseModel:
    """
    Base MiMo model interface for the Gibut Agents prototype.

    This is not the official MiMo API yet.
    It acts as a local reasoning placeholder that can later be replaced with:
    - the real MiMo API
    - an OpenAI-compatible API
    - a local LLM
    - a custom scoring model
    """

    def __init__(self, model_name: str = "mimo-base-prototype"):
        self.model_name = model_name

    def analyze(self, prompt: str, domain: str = "general") -> MimoResponse:
        text = prompt.lower()

        positive_terms = [
            "bullish", "rise", "up", "trend", "trending", "airdrop",
            "growth", "ai", "agent", "btc", "eth", "adoption", "momentum"
        ]
        negative_terms = [
            "scam", "rug", "down", "bearish", "hack",
            "exploit", "presale", "guaranteed", "100%", "risk"
        ]

        positive_score = sum(1 for term in positive_terms if term in text)
        negative_score = sum(1 for term in negative_terms if term in text)

        digest = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
        noise = int(digest[:2], 16) / 255 * 0.08

        if positive_score > negative_score:
            label = "YES"
            confidence = min(0.88, 0.55 + positive_score * 0.07 + noise)
            reasoning = "MimoBaseModel detected stronger positive signals than risk signals."
        elif negative_score > positive_score:
            label = "NO"
            confidence = min(0.88, 0.55 + negative_score * 0.07 + noise)
            reasoning = "MimoBaseModel detected stronger risk signals than positive signals."
        else:
            label = "UNKNOWN"
            confidence = 0.45 + noise
            reasoning = "MimoBaseModel did not detect a strong enough directional signal."

        return MimoResponse(label=label, confidence=confidence, reasoning=reasoning)
