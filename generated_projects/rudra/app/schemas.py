from datetime import date
from typing import Optional
from pydantic import BaseModel, EmailStr

class GuestBase(BaseModel):
    name: str
    email: EmailStr
    phone: str

class GuestCreate(GuestBase):
    pass

class Guest(GuestBase):
    id: int

    class Config:
        orm_mode = True

class RoomBase(BaseModel):
    room_number: str
    room_type: str
    price_per_night: float
    capacity: int

class RoomCreate(RoomBase):
    pass

class Room(RoomBase):
    id: int

    class Config:
        orm_mode = True

class BookingBase(BaseModel):
    guest_id: int
    room_id: int
    check_in_date: date
    check_out_date: date
    total_price: Optional[float] = None

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: int

    class Config:
        orm_mode = True