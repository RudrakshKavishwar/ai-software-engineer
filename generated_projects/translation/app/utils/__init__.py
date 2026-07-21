# -*- coding: utf-8 -*-

"""Utility functions and classes for the translation application."""

from fastapi import HTTPException
from typing import Optional, Any, Dict, List

__all__ = ["handle_exception"]

def handle_exception(error: Exception, status_code: int = 400, detail: Optional[str] = None) -> HTTPException:
    """
    Handle exceptions and return HTTPException with appropriate status code and detail.
    
    Args:
        error: The exception to handle.
        status_code: HTTP status code to return.
        detail: Custom error message. If None, str(error) will be used.
    
    Returns:
        HTTPException: The formatted exception to be raised.
    """
    if detail is None:
        detail = str(error)
    return HTTPException(status_code=status_code, detail=detail)