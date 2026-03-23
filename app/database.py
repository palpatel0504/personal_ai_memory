from sqlalchemy import create_engine, Column, Integer, Text, TIMESTAMP, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("DATABASE_URL not set")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

class Memory(Base):
    __tablename__ = "memories"
    __table_args__ = {'extend_existing': True}

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text)
    is_long_term = Column(Boolean, default=False)
    created_at = Column(TIMESTAMP, default=datetime.utcnow)

Base.metadata.create_all(bind=engine)


# 🔹 Save memory (short-term)
def save_memory_db(text):
    db = SessionLocal()
    mem = Memory(content=text)
    db.add(mem)
    db.commit()
    db.refresh(mem)
    db.close()
    return mem.id


# 🔹 Fetch by IDs
def get_memory_by_ids(ids):
    db = SessionLocal()
    results = db.query(Memory).filter(Memory.id.in_(ids)).all()
    db.close()
    return results