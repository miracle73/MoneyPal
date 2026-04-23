"""MoneyPal FastAPI app — orchestrates 4 agents."""
import os
import json
import re
import logging
from typing import Optional
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

load_dotenv()
logging.basicConfig(level=logging.INFO)
log = logging.getLogger("moneypal")

from agents import ProfilerAgent, DiagnosticAgent, AdvisorAgent, ActionAgent
from db.models import get_session, User, FinancialProfile, Conversation, ActionPlan
from queue_bus import publish

app = FastAPI(title="MoneyPal API", version="1.0.0")

FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "*")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in FRONTEND_ORIGIN.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

profiler = ProfilerAgent()
diagnostic = DiagnosticAgent()
advisor = AdvisorAgent()
action = ActionAgent()

_memory: dict[str, dict] = {}


def _store(user_id: str) -> dict:
    if user_id not in _memory:
        _memory[user_id] = {"history": [], "profile": None, "metrics": None, "advice": None, "plan": None}
    return _memory[user_id]


def _persist_message(user_id: str, role: str, agent: Optional[str], content: str) -> None:
    s = get_session()
    if not s:
        return
    try:
        if not s.get(User, user_id):
            s.add(User(id=user_id))
        s.add(Conversation(user_id=user_id, role=role, agent=agent, content=content))
        s.commit()
    except Exception as e:
        log.warning("DB persist failed: %s", e)
    finally:
        s.close()


def _persist_profile(user_id: str, profile: dict, metrics: dict) -> None:
    s = get_session()
    if not s:
        return
    try:
        s.add(FinancialProfile(
            user_id=user_id,
            income=profile.get("income", 0) or 0,
            expenses=profile.get("expenses", 0) or 0,
            debt=profile.get("debt", 0) or 0,
            savings=profile.get("savings", 0) or 0,
            goals=profile.get("goals", []),
            metrics=metrics,
        ))
        s.commit()
    except Exception as e:
        log.warning("DB profile persist failed: %s", e)
    finally:
        s.close()


def _persist_plan(user_id: str, plan: dict) -> None:
    s = get_session()
    if not s:
        return
    try:
        s.add(ActionPlan(user_id=user_id, plan=plan, progress={}))
        s.commit()
    except Exception as e:
        log.warning("DB plan persist failed: %s", e)
    finally:
        s.close()


class ChatIn(BaseModel):
    user_id: str
    message: str


class ChatOut(BaseModel):
    agent: str
    reply: str
    profile: Optional[dict] = None
    metrics: Optional[dict] = None
    advice: Optional[str] = None
    plan: Optional[dict] = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatOut)
def chat_endpoint(body: ChatIn):
    state = _store(body.user_id)
    state["history"].append({"role": "user", "content": body.message})
    _persist_message(body.user_id, "user", None, body.message)

    if state["plan"]:
        return ChatOut(agent="Action", reply="Your 30-day plan is ready — check the Action Plan page.",
                       profile=state["profile"], metrics=state["metrics"], advice=state["advice"], plan=state["plan"])

    try:
        reply = profiler.respond(state["history"])
    except Exception as e:
        log.exception("Profiler failed")
        raise HTTPException(status_code=502, detail=f"LLM error: {e}")

    state["history"].append({"role": "assistant", "content": reply})
    _persist_message(body.user_id, "assistant", "Profiler", reply)

    if "PROFILE_READY" in reply:
        match = re.search(r"\{[\s\S]*\}", reply.split("PROFILE_READY", 1)[1])
        if match:
            try:
                profile = json.loads(match.group(0))
                state["profile"] = profile
                metrics = DiagnosticAgent.compute(profile)
                state["metrics"] = metrics
                publish("Profiler", "Diagnostic", {"profile": profile})

                diag_text = diagnostic.respond(profile, metrics)
                _persist_message(body.user_id, "assistant", "Diagnostic", diag_text)
                publish("Diagnostic", "Advisor", {"metrics": metrics})

                advice = advisor.respond(profile, metrics)
                state["advice"] = advice
                _persist_message(body.user_id, "assistant", "Advisor", advice)
                publish("Advisor", "Action", {"advice": advice})

                plan = action.respond(profile, metrics, advice)
                state["plan"] = plan
                _persist_profile(body.user_id, profile, metrics)
                _persist_plan(body.user_id, plan)
                _persist_message(body.user_id, "assistant", "Action", json.dumps(plan))

                combined = f"{diag_text}\n\n{advice}\n\nYour 30-day plan is ready in the Action Plan tab."
                return ChatOut(agent="Advisor", reply=combined, profile=profile, metrics=metrics, advice=advice, plan=plan)
            except Exception as e:
                log.exception("Pipeline failed: %s", e)

    return ChatOut(agent="Profiler", reply=reply)


@app.get("/profile/{user_id}")
def get_profile(user_id: str):
    state = _store(user_id)
    if not state["profile"]:
        raise HTTPException(status_code=404, detail="No profile yet")
    return {"profile": state["profile"], "metrics": state["metrics"], "advice": state["advice"]}


@app.get("/action-plan/{user_id}")
def get_action_plan(user_id: str):
    state = _store(user_id)
    if not state["plan"]:
        raise HTTPException(status_code=404, detail="No plan yet")
    return {"plan": state["plan"]}


@app.get("/")
def root():
    return {"name": "MoneyPal", "docs": "/docs"}
