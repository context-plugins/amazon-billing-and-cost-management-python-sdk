from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .activity_reward import ActivityReward, ActivityRewardDict
from .enums.status_activity_summary import StatusActivitySummaryOrStr


class ActivitySummary(SdkBaseModel):
    activity_id: str = Field(alias="activityId")
    """A unique identifier that identifies the activity."""

    title: str
    """The title of the activity."""

    reward: ActivityReward
    """Exactly one member is set."""

    status: StatusActivitySummaryOrStr
    """The current status of the activity."""


class ActivitySummaryDict(TypedDict):
    activity_id: str
    title: str
    reward: ActivityRewardDict
    status: StatusActivitySummaryOrStr
