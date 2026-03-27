from sqlalchemy import (
    Column, String, Float, DateTime, Text,
    Integer, Numeric, ForeignKey, JSON
)
from sqlalchemy.orm import declarative_base
from sqlalchemy.sql import func
from datetime import datetime

# =========================================================
# BASE (ZENTRAL)
# =========================================================

Base = declarative_base()

# =========================================================
# COMPANY PROFILE
# =========================================================

class CompanyProfile(Base):
    __tablename__ = "company_profiles"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)
    industry = Column(String, default="handwerk")

    tone = Column(String, default="bodenständig")
    formality = Column(String, default="sie")
    style = Column(String, default="kurz")
    closing_style = Column(String, default="locker")

    email = Column(String)
    phone = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)

# =========================================================
# LEADS
# =========================================================

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    email = Column(String)
    phone = Column(String)

    message = Column(Text)

    category = Column(String)
    score = Column(Integer)

    status = Column(String, default="new")

    created_at = Column(DateTime, default=datetime.utcnow)

    analysis = Column(JSON)
    
    status = Column(String, default="lead")
    current_engine = Column(String, nullable=True)
    error = Column(String, nullable=True)
    
    FLOW_STEPS = [
    "lead",
    "analysis",
    "questions",
    "decision",
    "catalog",
    "pricing",
    "package",
    "offer",
    "pdf"
]

# =========================================================
# CATALOG ITEMS
# =========================================================

class CatalogItem(Base):
    __tablename__ = "catalog_items"

    id = Column(Integer, primary_key=True, index=True)

    key = Column(String)  # optional, aber sinnvoll

    name = Column(String, nullable=False)
    category = Column(String)
    description = Column(String)

    base_price = Column(Float, default=0)
    unit = Column(String, default="projekt")

    created_at = Column(DateTime, default=datetime.utcnow)

# =========================================================
# OFFERS
# =========================================================

class Offer(Base):
    __tablename__ = "offers"

    id = Column(Integer, primary_key=True, index=True)

    lead_id = Column(Integer, ForeignKey("leads.id", ondelete="CASCADE"))

    title = Column(String(255))
    description = Column(Text)

    price = Column(Numeric(10, 2))

    created_at = Column(DateTime, server_default=func.now())

# =========================================================
# USER EVENTS
# =========================================================

class UserEvent(Base):
    __tablename__ = "user_events"

    id = Column(Integer, primary_key=True, index=True)
    lead_id = Column(Integer)

    event_type = Column(String)
    data = Column(Text)

    created_at = Column(DateTime, default=datetime.utcnow)

# =========================================================
# MATCHES (KI)
# =========================================================

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)

    lead_id = Column(Integer, ForeignKey("leads.id", ondelete="CASCADE"))
    offer_id = Column(Integer, ForeignKey("offers.id", ondelete="CASCADE"))

    score = Column(Integer)
    recommendation = Column(Text)

    scoring_details = Column(JSON)

    created_at = Column(DateTime, server_default=func.now())

# =========================================================
# SYSTEM TRACE
# =========================================================

class SystemTrace(Base):
    __tablename__ = "system_trace"

    id = Column(Integer, primary_key=True, index=True)

    lead_id = Column(Integer, ForeignKey("leads.id", ondelete="CASCADE"))

    step = Column(String)
    data = Column(JSON)

    created_at = Column(DateTime, server_default=func.now())

# =========================================================
# MODULES
# =========================================================

class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    category = Column(String)

    description = Column(Text)

    active = Column(Integer, default=1)

# =========================================================
# ROLES
# =========================================================

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    hourly_rate = Column(Numeric(10, 2))
    capacity_per_day = Column(Integer)

# =========================================================
# TASKS
# =========================================================

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    module_id = Column(Integer, ForeignKey("modules.id", ondelete="CASCADE"))

    name = Column(String)
    description = Column(Text)

    estimated_hours = Column(Numeric(10, 2))

    role_id = Column(Integer, ForeignKey("roles.id"))

    order_index = Column(Integer)

# =========================================================
# QUESTIONS
# =========================================================

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)

    module_id = Column(Integer, ForeignKey("modules.id"))

    question = Column(Text)

    type = Column(String)
    options = Column(JSON)

    required = Column(Integer, default=1)
    sort_order = Column(Integer)

# =========================================================
# INTENTS
# =========================================================

class Intent(Base):
    __tablename__ = "intents"

    id = Column(Integer, primary_key=True, index=True)

    keyword = Column(String)
    category = Column(String)

    weight = Column(Numeric(3, 2))

# =========================================================
# DECISION RULES
# =========================================================

class DecisionRule(Base):
    __tablename__ = "decision_rules"

    id = Column(Integer, primary_key=True, index=True)

    project = Column(String)
    industry = Column(String)

    condition = Column(String)

    items = Column(String)

    priority = Column(Integer, default=1)