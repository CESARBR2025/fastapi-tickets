from fastapi import APIRouter
from app.db import get_conn 
from app.models import TicketUpdate

router = APIRouter(prefix="/tikets", tags=["Tickets"])

@router.post("/")
async def create_ticket(title: str, description: str):
  conn = await get_conn()
  row = await conn.fetchrow(
    "INSERT INTO tickets (title, description)" \
    "VALUES ($1, $2) RETURNING *;",
    title,
    description
      )
  await conn.close()
  return dict(row)


@router.get("/")
async def get_all_tikets():
  conn = await get_conn()
  rows = await conn.fetch("SELECT * FROM tickets ORDER BY id;")
  await conn.close()
  return [dict(row) for row in rows]

@router.get("/{ticket_id}")
async def get_ticket(ticket_id: int):
  conn = await get_conn()
  row = await conn.fetchrow(
    " SELECT * FROM tickets WHERE id = $1;",
    ticket_id
  )
  await conn.close()

  if not row:
    return {"error" : "Ticket no encontrado"}
  return dict(row)

@router.put("/{ticket_id}")
async def update_ticket(ticket_id: int, data: TicketUpdate):
  conn = await get_conn()

  #Generar actualizacion dinamica
  updates = []
  values = []

  if data.title is not None:
    updates.append("title = ${}".format(len(values) + 1))
    values.append(data.title)
  
  
  if data.description is not None:
    updates.append("description = ${}".format(len(values) + 1))
    values.append(data.description)


  if data.status is not None:
    updates.append("status = ${}".format(len(values) + 1))
    values.append(data.status)

  if not updates:
    return {"error": "No se enviaron campos para actualizar"}
  
  query = f"""
  UPDATE tickets
  SET {','.join(updates)}
WHERE id = ${len(values) + 1}
RETURNING *;
 """
  values.append(ticket_id)

  row = await conn.fetchrow(query, *values)
  await conn.close()

  if not row:
    return {"error" : "Ticket no encontrado"}
  
  return dict(row)
  
