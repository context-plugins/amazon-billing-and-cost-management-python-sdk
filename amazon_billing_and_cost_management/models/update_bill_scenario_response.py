from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_interval import BillInterval, BillIntervalDict
from .enums.group_sharing_preference import GroupSharingPreferenceOrStr
from .enums.status_update_bill_scenario_response import StatusUpdateBillScenarioResponseOrStr


class UpdateBillScenarioResponse(SdkBaseModel):
    id: str
    """The unique identifier of the updated bill scenario."""

    name: Optional[str] = UNSET
    """The updated name of the bill scenario."""

    bill_interval: Optional[BillInterval] = Field(default=UNSET, alias="billInterval")
    status: Optional[StatusUpdateBillScenarioResponseOrStr] = UNSET
    """The current status of the updated bill scenario."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the bill scenario was originally created."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The updated expiration timestamp for the bill scenario."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """An error message if the bill scenario update failed."""

    group_sharing_preference: Optional[GroupSharingPreferenceOrStr] = Field(
        default=UNSET, alias="groupSharingPreference"
    )
    """The setting for the reserved instance and savings plan group sharing used in this estimate."""

    cost_category_group_sharing_preference_arn: Optional[str] = Field(
        default=UNSET, alias="costCategoryGroupSharingPreferenceArn"
    )
    """The arn of the cost category used in the reserved and prioritized group sharing."""


class UpdateBillScenarioResponseDict(TypedDict):
    id: str
    name: NotRequired[str]
    bill_interval: NotRequired[BillIntervalDict]
    status: NotRequired[StatusUpdateBillScenarioResponseOrStr]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
    failure_message: NotRequired[str]
    group_sharing_preference: NotRequired[GroupSharingPreferenceOrStr]
    cost_category_group_sharing_preference_arn: NotRequired[str]
