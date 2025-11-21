import asyncpg
DATABASE_URL = "postgresql://admin:admin123@localhost:5432/tickets_db"
async def get_conn():
  return await asyncpg.connect(DATABASE_URL)