"""SQLAlchemy models + lazy engine. In-memory dict fallback if DATABASE_URL unset."""
import os
from datetime import datetime
from typing import Optional
from sqlalchemy import create_engine, Column, String, Integer, Float, DateTime, Text, JSON
from sqlalchemy.orm import declarative_base, sessionmaker, Session

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True)
    name = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)


class FinancialProfile(Base):
    __tablename__ = "financial_profiles"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, index=True)
    income = Column(Float, default=0)
    expenses = Column(Float, default=0)
    debt = Column(Float, default=0)
    savings = Column(Float, default=0)
    goals = Column(JSON, default=list)
    metrics = Column(JSON, default=dict)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Conversation(Base):
    __tablename__ = "conversations"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, index=True)
    role = Column(String)
    agent = Column(String, nullable=True)
    content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)


class ActionPlan(Base):
    __tablename__ = "action_plans"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, index=True)
    plan = Column(JSON)
    progress = Column(JSON, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow)


_engine = None
_SessionLocal = None


def get_engine():
    global _engine, _SessionLocal
    if _engine is None:
        url = os.getenv("DATABASE_URL")
        if not url:
            return None
        _engine = create_engine(url, pool_pre_ping=True)
        _SessionLocal = sessionmaker(bind=_engine, autoflush=False, autocommit=False)
        Base.metadata.create_all(_engine)
    return _engine


def get_session() -> Optional[Session]:
    if get_engine() is None:
        return None
    return _SessionLocal()
