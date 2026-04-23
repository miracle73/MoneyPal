"""Diagnostic Agent: computes ratios from profile."""
from .llm import chat

SYSTEM = """You are MoneyPal's Diagnostic Agent. Given a financial profile, compute and explain:
- Debt-to-income ratio (%)
- Emergency fund months (savings / monthly expenses)
- Savings rate ((income - expenses) / income * 100)
Return a short diagnosis (under 120 words) in plain Nigerian English."""


class DiagnosticAgent:
    name = "Diagnostic"

    @staticmethod
    def compute(profile: dict) -> dict:
        income = max(float(profile.get("income", 0) or 0), 1.0)
        expenses = float(profile.get("expenses", 0) or 0)
        debt = float(profile.get("debt", 0) or 0)
        savings = float(profile.get("savings", 0) or 0)
        return {
            "debt_to_income": round((debt / income) * 100, 1),
            "emergency_months": round(savings / max(expenses, 1.0), 1),
            "savings_rate": round(((income - expenses) / income) * 100, 1),
        }

    def respond(self, profile: dict, metrics: dict) -> str:
        msg = [{"role": "user", "content": f"Profile: {profile}\nMetrics: {metrics}\nGive diagnosis."}]
        return chat(SYSTEM, msg, max_tokens=300)
