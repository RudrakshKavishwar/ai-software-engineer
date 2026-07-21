from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models import Hotel
from app.schemas import HotelCreate, HotelResponse

router = APIRouter(
    prefix="/api/hotels",
    tags=["hotels"]
)

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=HotelResponse)
def create_hotel(hotel: HotelCreate, db: Session = Depends(get_db)):
    new_hotel = Hotel(**hotel.dict())
    db.add(new_hotel)
    db.commit()
    db.refresh(new_hotel)
    return new_hotel

@router.get("/", response_model=List[HotelResponse])
def get_hotels(db: Session = Depends(get_db)):
    hotels = db.query(Hotel).all()
    return hotels

@router.get("/{hotel_id}", response_model=HotelResponse)
def get_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Hotel with id {hotel_id} not found"
        )
    return hotel

@router.put("/{hotel_id}", response_model=HotelResponse)
def update_hotel(hotel_id: int, updated_hotel: HotelCreate, db: Session = Depends(get_db)):
    hotel_query = db.query(Hotel).filter(Hotel.id == hotel_id)
    hotel = hotel_query.first()
    if not hotel:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Hotel with id {hotel_id} not found"
        )
    hotel_query.update(updated_hotel.dict(), synchronize_session=False)
    db.commit()
    return hotel_query.first()

@router.delete("/{hotel_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_hotel(hotel_id: int, db: Session = Depends(get_db)):
    hotel = db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Hotel with id {hotel_id} not found"
        )
    db.delete(hotel)
    db.commit()