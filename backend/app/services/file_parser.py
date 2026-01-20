from pypdf import PdfReader
from fastapi import HTTPException
from io import BytesIO

async def extract_text(file):
  content = await file.read()
  filename = file.filename.lower()

  if file.content_type == "application/pdf" or filename.endswith(".pdf"):
    reader = PdfReader(BytesIO(content))
    return "\n".join(page.extract_text() or "" for page in reader.pages)
  
  if file.content_type in ("text/plain", "text/markdown")or filename.endswith((".txt", ".md")):
    return content.decode("utf-8")
  
  raise HTTPException(
    status_code=400,
    detail=f"Unsupported file type: {file.filename}"
  )
  
  