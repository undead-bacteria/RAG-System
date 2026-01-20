from app.core.database import Base
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from pgvector.sqlalchemy import Vector

class Embedding(Base):
  __tablename__ = "embeddings"
  id = Column(Integer, primary_key=True)
  document_id = Column(Integer, ForeignKey("documents.id"))
  content = Column(Text)
  embedding = Column(Vector(3072))