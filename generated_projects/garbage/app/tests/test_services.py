import pytest
from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from unittest.mock import AsyncMock, patch

from app.models.garbage_model import Garbage
from app.schemas.garbage_schema import GarbageCreate, GarbageUpdate
from app.services.garbage_service import GarbageService
from app.db.database import AsyncSession

@pytest.mark.asyncio
class TestGarbageService:
    async def test_create_garbage_success(self):
        mock_session = AsyncMock(spec=AsyncSession)
        garbage_data = GarbageCreate(name="Test Garbage", type="plastic", weight=1.5)
        
        with patch.object(GarbageService, '_validate_garbage', return_value=True):
            result = await GarbageService.create_garbage(mock_session, garbage_data)
            
        assert isinstance(result, Garbage)
        assert result.name == garbage_data.name
        mock_session.add.assert_called_once()
        mock_session.commit.assert_called_once()
        mock_session.refresh.assert_called_once()

    async def test_create_garbage_validation_failure(self):
        mock_session = AsyncMock(spec=AsyncSession)
        garbage_data = GarbageCreate(name="", type="invalid", weight=-1)
        
        with patch.object(GarbageService, '_validate_garbage', return_value=False):
            with pytest.raises(HTTPException) as exc_info:
                await GarbageService.create_garbage(mock_session, garbage_data)
                
        assert exc_info.value.status_code == 400

    async def test_get_garbage_by_id_success(self):
        mock_session = AsyncMock(spec=AsyncSession)
        test_garbage = Garbage(id=1, name="Test Garbage", type="plastic", weight=1.5)
        mock_session.get.return_value = test_garbage
        
        result = await GarbageService.get_garbage_by_id(mock_session, 1)
        
        assert result == test_garbage
        mock_session.get.assert_called_once_with(Garbage, 1)

    async def test_get_garbage_by_id_not_found(self):
        mock_session = AsyncMock(spec=AsyncSession)
        mock_session.get.return_value = None
        
        with pytest.raises(HTTPException) as exc_info:
            await GarbageService.get_garbage_by_id(mock_session, 999)
            
        assert exc_info.value.status_code == 404

    async def test_update_garbage_success(self):
        mock_session = AsyncMock(spec=AsyncSession)
        existing_garbage = Garbage(id=1, name="Old Name", type="plastic", weight=1.0)
        update_data = GarbageUpdate(name="New Name", weight=2.0)
        
        mock_session.get.return_value = existing_garbage
        
        result = await GarbageService.update_garbage(mock_session, 1, update_data)
        
        assert result.name == "New Name"
        assert result.weight == 2.0
        mock_session.commit.assert_called_once()
        mock_session.refresh.assert_called_once()

    async def test_delete_garbage_success(self):
        mock_session = AsyncMock(spec=AsyncSession)
        test_garbage = Garbage(id=1, name="Test Garbage", type="plastic", weight=1.5)
        mock_session.get.return_value = test_garbage
        
        result = await GarbageService.delete_garbage(mock_session, 1)
        
        assert result is True
        mock_session.delete.assert_called_once_with(test_garbage)
        mock_session.commit.assert_called_once()

    async def test_delete_garbage_not_found(self):
        mock_session = AsyncMock(spec=AsyncSession)
        mock_session.get.return_value = None
        
        with pytest.raises(HTTPException) as exc_info:
            await GarbageService.delete_garbage(mock_session, 999)
            
        assert exc_info.value.status_code == 404

    async def test_db_error_handling(self):
        mock_session = AsyncMock(spec=AsyncSession)
        mock_session.commit.side_effect = SQLAlchemyError("DB Error")
        
        with pytest.raises(HTTPException) as exc_info:
            await GarbageService.create_garbage(mock_session, GarbageCreate(name="Test", type="plastic", weight=1.0))
            
        assert exc_info.value.status_code == 500