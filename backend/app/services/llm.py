from google import genai
from app.core.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def generate_answer(context, question):
  prompt = f"""
          Context: {context}
          
          Question: {question}
          
          Answer:
          """.strip()
  res = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt,
  )
  return res.text