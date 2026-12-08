from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group_sharing_preference import GroupSharingPreferenceOrStr


class UpdateBillScenarioRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the bill scenario to update."""

    name: Optional[str] = UNSET
    """The new name for the bill scenario."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The new expiration date for the bill scenario."""

    group_sharing_preference: Optional[GroupSharingPreferenceOrStr] = Field(
        default=UNSET, alias="groupSharingPreference"
    )
    """The setting for the reserved instance and savings plan group sharing used in this estimate."""

    cost_category_group_sharing_preference_arn: Optional[str] = Field(
        default=UNSET, alias="costCategoryGroupSharingPreferenceArn"
    )
    """The arn of the cost category used in the reserved and prioritized group sharing."""


class UpdateBillScenarioRequestDict(TypedDict):
    identifier: str
    name: NotRequired[str]
    expires_at: NotRequired[str]
    group_sharing_preference: NotRequired[GroupSharingPreferenceOrStr]
    cost_category_group_sharing_preference_arn: NotRequired[str]
