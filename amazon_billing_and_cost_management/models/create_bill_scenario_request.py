from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group_sharing_preference import GroupSharingPreferenceOrStr


class CreateBillScenarioRequest(SdkBaseModel):
    name: str
    """A descriptive name for the bill scenario."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the bill scenario."""

    group_sharing_preference: Optional[GroupSharingPreferenceOrStr] = Field(
        default=UNSET, alias="groupSharingPreference"
    )
    """The setting for the reserved instance and savings plan group sharing used in this estimate."""

    cost_category_group_sharing_preference_arn: Optional[str] = Field(
        default=UNSET, alias="costCategoryGroupSharingPreferenceArn"
    )
    """The arn of the cost category used in the reserved and prioritized group sharing."""


class CreateBillScenarioRequestDict(TypedDict):
    name: str
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    group_sharing_preference: NotRequired[GroupSharingPreferenceOrStr]
    cost_category_group_sharing_preference_arn: NotRequired[str]
