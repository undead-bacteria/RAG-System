from fastapi import APIRouter, UploadFile, Depends, HTTPException, File
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import AsyncSessionLocal
from typing import AsyncGenerator
from app.models.document import Document
from app.models.embedding import Embedding
from app.services.chunker import chunk_text
from app.services.embeddings import embed_text
from app.services.retreiver import retrieve 
from app.services.llm import generate_answer 
from app.services.file_parser import extract_text 

router = APIRouter()

async def get_db() -> AsyncGenerator[AsyncSession, None]:
  async with AsyncSessionLocal() as session:
    yield session

@router.get("/")
async def home():
    return {"message": "Server is running"}


@router.post("/upload")
async def upload(file: UploadFile = File(...), db: AsyncSession = Depends(get_db)):
  text = await extract_text(file)

  if not text.strip():
    raise HTTPException(status_code=400, detail="Empty dcoument")
  
  doc = Document(filename=file.filename)
  db.add(doc)
  await db.commit()
  await db.refresh(doc)

  chunks = chunk_text(text)
  
  for c in chunks:
    emb = embed_text(c)
    db.add(Embedding(document_id=doc.id, content=c, embedding=emb))
  await db.commit()
  return {"status": "uploaded"}
  

@router.post("/chat")
async def chat(question: str, db: AsyncSession = Depends(get_db)):
  question_emb = embed_text(question)
  chunks = await retrieve(db, question_emb)
  context = "\n".join(chunks)
  answer = generate_answer(context, question)
  return {"answer": answer}