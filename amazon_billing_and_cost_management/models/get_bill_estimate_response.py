from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_estimate_cost_summary import BillEstimateCostSummary, BillEstimateCostSummaryDict
from .bill_interval import BillInterval, BillIntervalDict
from .enums.group_sharing_preference import GroupSharingPreferenceOrStr
from .enums.status_aws_cost_explorer_service_bill_estimate_api import StatusAwsCostExplorerServiceBillEstimateApiOrStr


class GetBillEstimateResponse(SdkBaseModel):
    id: str
    """The unique identifier of the retrieved bill estimate."""

    name: Optional[str] = UNSET
    """The name of the retrieved bill estimate."""

    status: Optional[StatusAwsCostExplorerServiceBillEstimateApiOrStr] = UNSET
    """The current status of the bill estimate."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """An error message if the bill estimate retrieval failed."""

    bill_interval: Optional[BillInterval] = Field(default=UNSET, alias="billInterval")
    cost_summary: Optional[BillEstimateCostSummary] = Field(default=UNSET, alias="costSummary")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the bill estimate was created."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The timestamp when the bill estimate will expire."""

    group_sharing_preference: Optional[GroupSharingPreferenceOrStr] = Field(
        default=UNSET, alias="groupSharingPreference"
    )
    """The setting for the reserved instance and savings plan group sharing used in this estimate."""

    cost_category_group_sharing_preference_arn: Optional[str] = Field(
        default=UNSET, alias="costCategoryGroupSharingPreferenceArn"
    )
    """The arn of the cost category used in the reserved and prioritized group sharing."""

    cost_category_group_sharing_preference_effective_date: Optional[str] = Field(
        default=UNSET, alias="costCategoryGroupSharingPreferenceEffectiveDate"
    )
    """Timestamp of the effective date of the cost category used in the group sharing settings."""


class GetBillEstimateResponseDict(TypedDict):
    id: str
    name: NotRequired[str]
    status: NotRequired[StatusAwsCostExplorerServiceBillEstimateApiOrStr]
    failure_message: NotRequired[str]
    bill_interval: NotRequired[BillIntervalDict]
    cost_summary: NotRequired[BillEstimateCostSummaryDict]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
    group_sharing_preference: NotRequired[GroupSharingPreferenceOrStr]
    cost_category_group_sharing_preference_arn: NotRequired[str]
    cost_category_group_sharing_preference_effective_date: NotRequired[str]
