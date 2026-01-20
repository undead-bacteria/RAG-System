from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession
from pgvector.sqlalchemy import Vector


async def retrieve(db: AsyncSession, query_embedding, limit=5):
  sql = text("""
      SELECT content 
      FROM embeddings
      ORDER BY embedding <-> :query
      LIMIT :limit
  """)
  vector_str = "[" + ",".join(map(str, query_embedding)) + "]"
  res = await db.execute(sql, {"query": vector_str, "limit": limit})
  rows = res.all()
  return [row[0] for row in rows]
