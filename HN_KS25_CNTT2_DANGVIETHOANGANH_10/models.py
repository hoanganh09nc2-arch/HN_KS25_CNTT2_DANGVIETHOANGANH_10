from sqlalchemy import Column, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base

class Movie(Base):
    __tablename__ = "movie"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    director = Column(String(100), nullable=True)

    tickets = relationship("Ticket", back_populates="movie")


class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    ticket_code = Column(String(20), unique=True, nullable=False, index=True)
    seat_number = Column(String(10), nullable=False)
    price = Column(Float, nullable=False)
    movie_id = Column(Integer, ForeignKey("movie.id"), nullable=False)

    movie = relationship("Movie", back_populates="tickets")








































































































































# 