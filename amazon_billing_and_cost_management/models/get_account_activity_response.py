from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .activity_reward import ActivityReward, ActivityRewardDict
from .enums.status_get_account_activity_response import StatusGetAccountActivityResponseOrStr


class GetAccountActivityResponse(SdkBaseModel):
    activity_id: str = Field(alias="activityId")
    """A unique identifier that identifies the activity."""

    title: str
    """A short activity title."""

    description: str
    """Provides detailed information about the activity and its expected outcomes."""

    status: StatusGetAccountActivityResponseOrStr
    """The current activity status."""

    instructions_url: str = Field(alias="instructionsUrl")
    """The URL resource that provides guidance on activity requirements and completion."""

    reward: ActivityReward
    """Exactly one member is set."""

    estimated_time_to_complete_in_minutes: Optional[int] = Field(
        default=UNSET, alias="estimatedTimeToCompleteInMinutes"
    )
    """The estimated time to complete the activity. This is the duration in minutes."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The time by which the activity must be completed to receive a reward."""

    started_at: Optional[str] = Field(default=UNSET, alias="startedAt")
    """The timestamp when the activity started. This field appears only for activities in the IN_PROGRESS or COMPLETED
    states."""

    completed_at: Optional[str] = Field(default=UNSET, alias="completedAt")
    """The timestamp when the activity is completed. This field appears only for activities in the COMPLETED state."""


class GetAccountActivityResponseDict(TypedDict):
    activity_id: str
    title: str
    description: str
    status: StatusGetAccountActivityResponseOrStr
    instructions_url: str
    reward: ActivityRewardDict
    estimated_time_to_complete_in_minutes: NotRequired[int]
    expires_at: NotRequired[str]
    started_at: NotRequired[str]
    completed_at: NotRequired[str]
