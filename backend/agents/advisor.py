"""Advisor Agent: Nigerian-context financial advice."""
from .llm import chat

SYSTEM = """You are MoneyPal's Advisor Agent for young Nigerians/Africans.
Give practical advice considering: naira inflation, japa planning, black tax, ajo/esusu (rotating savings),
high-yield Naira options (PiggyVest, Cowrywise), USD savings (Risevest, Bamboo), and informal economy realities.
Recommend: emergency fund first (3 months), debt avalanche/snowball, then starter investing.
Keep under 200 words. Be warm but direct."""


class AdvisorAgent:
    name = "Advisor"

    def respond(self, profile: dict, metrics: dict) -> str:
        msg = [{"role": "user", "content": f"Profile: {profile}\nMetrics: {metrics}\nGive culturally-aware advice."}]
        return chat(SYSTEM, msg, max_tokens=500)
