"""Action Agent: outputs a 30-day action plan with weekly check-ins."""
import json
import re
from .llm import chat

SYSTEM = """You are MoneyPal's Action Agent. Output a 30-day plan as STRICT JSON only, no prose.
Schema:
{"weeks":[
  {"week":1,"focus":"...","tasks":["...","...","..."]},
  {"week":2,"focus":"...","tasks":["...","...","..."]},
  {"week":3,"focus":"...","tasks":["...","...","..."]},
  {"week":4,"focus":"...","tasks":["...","...","..."]}
]}
Tasks must be specific, Naira-denominated, actionable for a Nigerian young professional."""


class ActionAgent:
    name = "Action"

    def respond(self, profile: dict, metrics: dict, advice: str) -> dict:
        msg = [{"role": "user", "content": f"Profile: {profile}\nMetrics: {metrics}\nAdvice: {advice}\nReturn JSON plan."}]
        raw = chat(SYSTEM, msg, max_tokens=900, temperature=0.4)
        match = re.search(r"\{[\s\S]*\}", raw)
        if not match:
            return self._fallback()
        try:
            return json.loads(match.group(0))
        except json.JSONDecodeError:
            return self._fallback()

    @staticmethod
    def _fallback() -> dict:
        return {"weeks": [
            {"week": 1, "focus": "Track every naira", "tasks": ["List all income sources", "Log every expense daily", "Open a PiggyVest account"]},
            {"week": 2, "focus": "Build mini emergency fund", "tasks": ["Save NGN 20,000 minimum", "Cancel one subscription", "Cook at home 5 days"]},
            {"week": 3, "focus": "Tackle highest-interest debt", "tasks": ["List debts by interest rate", "Pay extra on top one", "Negotiate any informal loans"]},
            {"week": 4, "focus": "Start investing", "tasks": ["Try Cowrywise Halal/Money Market", "Read 1 book chapter on investing", "Set 3-month savings target"]},
        ]}
