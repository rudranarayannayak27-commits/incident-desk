from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

tickets = []

class Ticket(BaseModel):
    title: str
    description: str

class TicketUpdate(BaseModel):
    status: Literal["open", "in_progress", "closed"]

@app.get("/")
def home():
    return {"message": "welcome to incident desk"}

@app.get("/tickets")
def get_tickets():
    return tickets

@app.post("/tickets", status_code=201)
def create_ticket(ticket: Ticket):
    new_ticket = {
        "id": len(tickets) + 1,
        "title": ticket.title,
        "description": ticket.description,
        "status": "open"
    }
    tickets.append(new_ticket)
    return new_ticket

@app.patch("/tickets/{ticket_id}")
def update_ticket(ticket_id: int, update: TicketUpdate):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["status"] = update.status
            return ticket

    raise HTTPException(
        status_code=404,
        detail="Ticket not found"
    )
