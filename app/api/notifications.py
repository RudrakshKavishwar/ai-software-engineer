from fastapi import APIRouter

from app.state.notification_state import NotificationState

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)


@router.get("/")
def get_notifications():

    return {
        "notifications": NotificationState.get()
    }


@router.delete("/")
def clear_notifications():

    NotificationState.clear()

    return {
        "message": "Notifications cleared."
    }


@router.post("/{notification_id}/read")
def mark_read(notification_id: int):

    NotificationState.read(notification_id)

    return {
        "message": "Notification marked as read."
    }