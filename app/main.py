from fastapi import FastAPI
from app.routes.tickets import router as tickets_router

app = FastAPI()

app.include_router(tickets_router)

@app.get("/")
def root():
  return {"message": "API funcionando con FastAPI + asyncpg"}