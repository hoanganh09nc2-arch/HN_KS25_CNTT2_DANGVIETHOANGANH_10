from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from services import TicketCreate, create_ticket_service, delete_movie_service, get_tickets_service


app = FastAPI()

@app.get("/")
def root():
    return {
        "statusCode": 200,
        "error": None,
        "message": "API đang chạy",
        "data": None,
    }


@app.get("/tickets")
def api_get_tickets(db: Session = Depends(get_db)):
    return get_tickets_service(db)


@app.post("/tickets")
def api_create_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    return create_ticket_service(ticket, db)


@app.delete("/movies/{id}")
def api_delete_movie(id: int, db: Session = Depends(get_db)):
    return delete_movie_service(id, db)









































