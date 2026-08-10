from typing import Optional
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session, joinedload

from models import Movie, Ticket


class MovieResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    director: Optional[str] = None


class TicketCreate(BaseModel):
    ticket_code: str = Field(..., min_length=6, max_length=20)
    seat_number: str = Field(..., min_length=2, max_length=10)
    price: float = Field(..., gt=0)
    movie_id: int


class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    ticket_code: str
    seat_number: str
    price: float
    movie: MovieResponse


def get_tickets_service(db: Session):
    tickets = db.query(Ticket).options(joinedload(Ticket.movie)).all()
    data = [TicketResponse.model_validate(t).model_dump() for t in tickets]

    return {
        "statusCode": 200,
        "error": None,
        "message": "Lấy danh sách vé thành công",
        "data": data,
    }


def create_ticket_service(ticket: TicketCreate, db: Session):
    movie = db.query(Movie).filter(Movie.id == ticket.movie_id).first()
    if not movie:
        return JSONResponse(
            status_code=404,
            content={
                "statusCode": 404,
                "error": "Not Found",
                "message": "Phim không tồn tại",
                "data": None,
            },
        )

    existing = db.query(Ticket).filter(Ticket.ticket_code == ticket.ticket_code).first()
    if existing:
        return JSONResponse(
            status_code=400,
            content={
                "statusCode": 400,
                "error": "Bad Request",
                "message": "Mã vé đã tồn tại",
                "data": None,
            },
        )

    new_ticket = Ticket(
        ticket_code=ticket.ticket_code,
        seat_number=ticket.seat_number,
        price=ticket.price,
        movie_id=ticket.movie_id,
    )
    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    data = TicketResponse.model_validate(new_ticket).model_dump()

    return JSONResponse(
        status_code=201,
        content={
            "statusCode": 201,
            "error": None,
            "message": "Thêm vé thành công",
            "data": data,
        },
    )


def delete_movie_service(id: int, db: Session):
    movie = db.query(Movie).filter(Movie.id == id).first()
    if not movie:
        return JSONResponse(
            status_code=404,
            content={
                "statusCode": 404,
                "error": "Not Found",
                "message": "Phim không tồn tại",
                "data": None,
            },
        )

    ticket_count = db.query(Ticket).filter(Ticket.movie_id == id).count()
    if ticket_count > 0:
        return JSONResponse(
            status_code=400,
            content={
                "statusCode": 400,
                "error": "Bad Request",
                "message": "Không thể xóa phim vì đang có vé thuộc phim này",
                "data": None,
            },
        )

    db.delete(movie)
    db.commit()

    return {
        "statusCode": 200,
        "error": None,
        "message": "Xóa phim thành công",
        "data": None,
    }



































































































































































