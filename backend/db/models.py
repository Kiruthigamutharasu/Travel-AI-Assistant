from sqlalchemy import Column, Integer, String
from .database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    pnr = Column(String)
    status = Column(String)