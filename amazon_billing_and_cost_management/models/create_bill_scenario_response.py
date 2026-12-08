from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_interval import BillInterval, BillIntervalDict
from .enums.group_sharing_preference import GroupSharingPreferenceOrStr
from .enums.status_aws_cost_explorer_service_bill_scenario_api import StatusAwsCostExplorerServiceBillScenarioApiOrStr


class CreateBillScenarioResponse(SdkBaseModel):
    id: str
    """The unique identifier for the created bill scenario."""

    name: Optional[str] = UNSET
    """The name of the created bill scenario."""

    bill_interval: Optional[BillInterval] = Field(default=UNSET, alias="billInterval")
    status: Optional[StatusAwsCostExplorerServiceBillScenarioApiOrStr] = UNSET
    """The current status of the bill scenario."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the bill scenario was created."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The timestamp when the bill scenario will expire."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """An error message if the bill scenario creation failed."""

    group_sharing_preference: Optional[GroupSharingPreferenceOrStr] = Field(
        default=UNSET, alias="groupSharingPreference"
    )
    """The setting for the reserved instance and savings plan group sharing used in this estimate."""

    cost_category_group_sharing_preference_arn: Optional[str] = Field(
        default=UNSET, alias="costCategoryGroupSharingPreferenceArn"
    )
    """The arn of the cost category used in the reserved and prioritized group sharing."""


class CreateBillScenarioResponseDict(TypedDict):
    id: str
    name: NotRequired[str]
    bill_interval: NotRequired[BillIntervalDict]
    status: NotRequired[StatusAwsCostExplorerServiceBillScenarioApiOrStr]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
    failure_message: NotRequired[str]
    group_sharing_preference: NotRequired[GroupSharingPreferenceOrStr]
    cost_category_group_sharing_preference_arn: NotRequired[str]
