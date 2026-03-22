from sqlalchemy import Column, String, DateTime, Text, Integer, Numeric, ForeignKey, JSON
from sqlalchemy.sql import func
from datetime import datetime

from database.connection import Base


# ==========================
# LEADS
# ==========================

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

    analysis = Column(JSON, nullable=True)


# ==========================
# OFFERS
# ==========================

class Offer(Base):
    __tablename__ = "offers"

    id = Column(Integer, primary_key=True, index=True)

    lead_id = Column(Integer, ForeignKey("leads.id", ondelete="CASCADE"))

    title = Column(String(255))
    description = Column(Text)

    price = Column(Numeric(10, 2))

    created_at = Column(DateTime, server_default=func.now())

class UserEvent(Base):
    __tablename__ = "user_events"

    id = Column(Integer, primary_key=True, index=True)
    lead_id = Column(Integer, nullable=True)
    event_type = Column(String)
    data = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

# ==========================
# MATCHES (KI Empfehlungen)
# ==========================

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)

    lead_id = Column(Integer, ForeignKey("leads.id", ondelete="CASCADE"))

    offer_id = Column(Integer, ForeignKey("offers.id", ondelete="CASCADE"))

    score = Column(Integer)

    recommendation = Column(Text)

    scoring_details = Column(JSON)

    created_at = Column(DateTime, server_default=func.now())


# ==========================
# SYSTEM TRACE (Debug / KI)
# ==========================

class SystemTrace(Base):
    __tablename__ = "system_trace"

    id = Column(Integer, primary_key=True, index=True)

    lead_id = Column(Integer, ForeignKey("leads.id", ondelete="CASCADE"))

    step = Column(String)

    data = Column(JSON)

    created_at = Column(DateTime, server_default=func.now())


# ==========================
# MODULES (Projektbausteine)
# ==========================

class Module(Base):
    __tablename__ = "modules"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    category = Column(String)

    description = Column(Text)

    active = Column(Integer, default=1)


# ==========================
# ROLES (Ressourcen)
# ==========================

class Role(Base):
    __tablename__ = "roles"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    hourly_rate = Column(Numeric(10, 2))

    capacity_per_day = Column(Integer)


# ==========================
# TASKS (Arbeitsschritte)
# ==========================

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)

    module_id = Column(Integer, ForeignKey("modules.id", ondelete="CASCADE"))

    name = Column(String)
    description = Column(Text)

    estimated_hours = Column(Numeric(10, 2))

    role_id = Column(Integer, ForeignKey("roles.id"))

    order_index = Column(Integer)


# ==========================
# QUESTIONS (Projektfragen)
# ==========================

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)

    module_id = Column(Integer, ForeignKey("modules.id"))

    question = Column(Text)

    type = Column(String)

    options = Column(JSON)

    required = Column(Integer, default=1)

    sort_order = Column(Integer)


# ==========================
# INTENTS (KI-Erkennung)
# ==========================

class Intent(Base):
    __tablename__ = "intents"

    id = Column(Integer, primary_key=True, index=True)

    keyword = Column(String)

    category = Column(String)

    weight = Column(Numeric(3, 2))