from fastapi import APIRouter

from app.services.settings_service import SettingsService

router = APIRouter(
    prefix="/settings",
    tags=["Settings"]
)


@router.get("/")
def get_settings():

    return SettingsService.get()


@router.put("/")
def save_settings(
    settings: dict
):

    return SettingsService.save(
        settings
    )