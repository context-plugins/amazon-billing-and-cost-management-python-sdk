from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_estimate_cost_summary import BillEstimateCostSummary, BillEstimateCostSummaryDict
from .bill_interval import BillInterval, BillIntervalDict
from .enums.group_sharing_preference import GroupSharingPreferenceOrStr
from .enums.status_create_bill_estimate_response import StatusCreateBillEstimateResponseOrStr


class CreateBillEstimateResponse(SdkBaseModel):
    id: str
    """The unique identifier of your newly created Bill estimate."""

    name: Optional[str] = UNSET
    """The name of your newly created Bill estimate."""

    status: Optional[StatusCreateBillEstimateResponseOrStr] = UNSET
    """The status of your newly created Bill estimate. Bill estimate creation can take anywhere between 8 to 12 hours.
    The status will allow you to identify when the Bill estimate is complete or has failed."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """This attribute provides the reason if a Bill estimate result generation fails."""

    bill_interval: Optional[BillInterval] = Field(default=UNSET, alias="billInterval")
    cost_summary: Optional[BillEstimateCostSummary] = Field(default=UNSET, alias="costSummary")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the Bill estimate create process was started (not when it successfully completed or
    failed)."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The timestamp of when the Bill estimate will expire. A Bill estimate becomes inaccessible after expiration."""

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


class CreateBillEstimateResponseDict(TypedDict):
    id: str
    name: NotRequired[str]
    status: NotRequired[StatusCreateBillEstimateResponseOrStr]
    failure_message: NotRequired[str]
    bill_interval: NotRequired[BillIntervalDict]
    cost_summary: NotRequired[BillEstimateCostSummaryDict]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
    group_sharing_preference: NotRequired[GroupSharingPreferenceOrStr]
    cost_category_group_sharing_preference_arn: NotRequired[str]
    cost_category_group_sharing_preference_effective_date: NotRequired[str]
