from sqlalchemy import Column, Integer, String, DateTime, Text, Enum, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    telegram_id = Column(String(64), unique=True, index=True, nullable=False)
    lang = Column(String(8), default='ar')
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class HifdhProgress(Base):
    __tablename__ = 'hifdh_progress'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    surah = Column(Integer, nullable=False)
    ayah_start = Column(Integer, nullable=False)
    ayah_end = Column(Integer, nullable=False)
    state = Column(String(32), default='started')
    notes = Column(Text, default='')
    updated_at = Column(DateTime, default=datetime.datetime.utcnow)
    user = relationship('User')
