from .base import CRUDBase
from app.models.grocery import Grocery
from app.schemas.grocery import GroceryCreate, GroceryUpdate

grocery = CRUDBase[Grocery, GroceryCreate, GroceryUpdate](Grocery)