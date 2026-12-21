from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

tickets = []

class Ticket(BaseModel):
    title: str
    description: str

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
