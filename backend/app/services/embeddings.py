from google import genai
from app.core.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def embed_text(text):
  res = client.models.embed_content(model="gemini-embedding-001", contents=text)
  return res.embeddings[0].values