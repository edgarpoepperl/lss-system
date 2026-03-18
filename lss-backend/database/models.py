from sqlalchemy import Column, String, DateTime, Text, Integer, Numeric, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
import datetime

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

    status = Column(String, default="neu")

    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    analysis = Column(JSONB, nullable=True)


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

    scoring_details = Column(JSONB)

    created_at = Column(DateTime, server_default=func.now())


# ==========================
# SYSTEM TRACE (Debug / KI)
# ==========================

class SystemTrace(Base):
    __tablename__ = "system_trace"

    id = Column(Integer, primary_key=True, index=True)

    lead_id = Column(Integer, ForeignKey("leads.id", ondelete="CASCADE"))

    step = Column(String)

    data = Column(JSONB)

    created_at = Column(DateTime, server_default=func.now())


# ==========================
# CATALOG (Leistungen)
# ==========================

class CatalogItem(Base):
    __tablename__ = "catalog_items"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    description = Column(Text)

    category = Column(String)


class CatalogPrice(Base):
    __tablename__ = "catalog_prices"

    id = Column(Integer, primary_key=True, index=True)

    catalog_item_id = Column(Integer, ForeignKey("catalog_items.id", ondelete="CASCADE"))

    price_net = Column(Numeric(10, 2))

    is_active = Column(Integer, default=1)


# ==========================
# QUESTIONS (Projektfragen)
# ==========================

class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)

    project = Column(String)
    module = Column(String)

    question = Column(Text)

    type = Column(String)

    options = Column(JSONB)

    sort_order = Column(Integer)