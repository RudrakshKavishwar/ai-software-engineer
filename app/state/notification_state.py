from datetime import datetime


class NotificationState:

    notifications = []

    @classmethod
    def add(
        cls,
        title: str,
        message: str,
        level: str = "info"
    ):

        cls.notifications.insert(
            0,
            {
                "id": len(cls.notifications) + 1,
                "title": title,
                "message": message,
                "level": level,
                "time": datetime.now().strftime("%I:%M %p"),
                "read": False,
            }
        )

    @classmethod
    def get(cls):
        return cls.notifications

    @classmethod
    def clear(cls):
        cls.notifications.clear()

    @classmethod
    def read(cls, notification_id: int):

        for item in cls.notifications:

            if item["id"] == notification_id:

                item["read"] = True