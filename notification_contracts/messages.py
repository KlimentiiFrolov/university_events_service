from datetime import datetime
from enum import StrEnum
from uuid import UUID

from pydantic import BaseModel, Field, model_validator

class EventType(StrEnum):
    REGISTRATION_CREATED = "registration.created"
    REGISTRATION_CANCELLED = "registration.cancelled"
    EVENT_UPDATED = "event.updated"
    EVENT_CANCELLED = "event.cancelled"

class RegistrationNotificationData(BaseModel):
    event_id: int
    event_title: str
    participant_id: int
    participant_name: str

class EventNotificationData(BaseModel):
    event_id: int
    event_title: str
    event_date: datetime
    location: str
    changed_fields: list[str] = Field(default_factory=list)

class NotificationMessage(BaseModel):
    message_id: UUID
    event_id: UUID
    type: EventType
    occurred_at: datetime
    recipient_ids: list[int]
    data: RegistrationNotificationData | EventNotificationData

    @model_validator(mode="after")
    def validate_data_type(self) -> "NotificationMessage":
        if self.type in (
                EventType.REGISTRATION_CREATED,
                EventType.REGISTRATION_CANCELLED,
        ):
            expected_type = RegistrationNotificationData
        else:
            expected_type = EventNotificationData

        if not isinstance(self.data, expected_type):
            raise ValueError(
                f"Invalid data type for event {self.type}"
            )

        return self

