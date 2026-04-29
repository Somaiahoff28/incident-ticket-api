from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Incident Ticket Management API",
    description="A beginner-friendly API to manage customer support tickets",
    version="1.0.0"
)

# Ticket request model
class Ticket(BaseModel):
    customer_name: str
    issue_type: str
    priority: str
    status: str
    description: str


# Temporary in-memory database
tickets = []
ticket_id_counter = 1


@app.get("/")
def home():
    return {"message": "Welcome to Incident Ticket Management API"}


@app.get("/health")
def health_check():
    return {"status": "API is running successfully"}


@app.post("/tickets")
def create_ticket(ticket: Ticket):
    global ticket_id_counter

    new_ticket = {
        "id": ticket_id_counter,
        "customer_name": ticket.customer_name,
        "issue_type": ticket.issue_type,
        "priority": ticket.priority,
        "status": ticket.status,
        "description": ticket.description
    }

    tickets.append(new_ticket)
    ticket_id_counter += 1

    return {
        "message": "Ticket created successfully",
        "ticket": new_ticket
    }


@app.get("/tickets")
def get_all_tickets():
    return {
        "total_tickets": len(tickets),
        "tickets": tickets
    }


@app.get("/tickets/{ticket_id}")
def get_ticket_by_id(ticket_id: int):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    raise HTTPException(status_code=404, detail="Ticket not found")


@app.put("/tickets/{ticket_id}")
def update_ticket(ticket_id: int, updated_ticket: Ticket):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["customer_name"] = updated_ticket.customer_name
            ticket["issue_type"] = updated_ticket.issue_type
            ticket["priority"] = updated_ticket.priority
            ticket["status"] = updated_ticket.status
            ticket["description"] = updated_ticket.description

            return {
                "message": "Ticket updated successfully",
                "ticket": ticket
            }

    raise HTTPException(status_code=404, detail="Ticket not found")


@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            tickets.remove(ticket)

            return {
                "message": "Ticket deleted successfully",
                "deleted_ticket": ticket
            }

    raise HTTPException(status_code=404, detail="Ticket not found")