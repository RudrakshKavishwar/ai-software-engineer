# Utility functions for the hotel management app

from datetime import datetime
from typing import Any, Dict, Optional
from fastapi import HTTPException
from pydantic import BaseModel

def validate_date_range(start_date: str, end_date: str) -> None:
    """Validate that start date is before end date"""
    try:
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end = datetime.strptime(end_date, "%Y-%m-%d")
        if start >= end:
            raise HTTPException(
                status_code=400,
                detail="Start date must be before end date"
            )
    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid date format. Use YYYY-MM-DD"
        )

def exclude_fields(model: BaseModel, exclude: set) -> Dict[str, Any]:
    """Exclude specified fields from a Pydantic model"""
    return {k: v for k, v in model.dict().items() if k not in exclude}

def pagination_params(
    skip: int = 0,
    limit: int = 100
) -> Dict[str, int]:
    """Return pagination parameters"""
    return {"skip": skip, "limit": limit}

def handle_db_errors(func):
    """Decorator to handle common database errors"""
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Database error: {str(e)}"
            )
    return wrapper