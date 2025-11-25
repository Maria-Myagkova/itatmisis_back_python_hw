# Тут хранятся модели данных, которые используются в СУБД.
import uuid
from datetime import UTC, datetime
from sqlalchemy import Column, DateTime, Text, Integer, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

def _uuid4_as_str() -> str:
    return str(uuid.uuid4())

def utcnow() -> datetime:
    return datetime.now(UTC)
class Link(Base):
    __tablename__ = "link"
    id = Column(Integer, primary_key=True,autoincrement=True)
    real_link = Column(Text, nullable=False)
    short_link = Column(Text, nullable=False, unique=True)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)
    usages = relationship("LinkUsage", back_populates="link")
class LinkUsage(Base):
    __tablename__ = "link_usage"
    id = Column(Integer, primary_key=True,autoincrement=True)
    link_id = Column(Integer, ForeignKey("link.id"), nullable=False)
    ip_address = Column(Text)
    user_agent = Column(Text)
    accessed_at = Column(DateTime(timezone=True), nullable=False, default=utcnow)

    link = relationship("Link", back_populates="usages")
