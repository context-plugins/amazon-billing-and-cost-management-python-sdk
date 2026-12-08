from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_view_segment_time_range import BillingViewSegmentTimeRange, BillingViewSegmentTimeRangeDict
from .enums.domain import DomainOrStr


class BillingViewSegmentsListElement(SdkBaseModel):
    domain: Optional[DomainOrStr] = UNSET
    """The billing domain for this segment. The following values are valid: PRO_FORMA - Data shaped by Billing Conductor
    that doesn't reflect the final charges owed to Amazon Web Services. BILLABLE - Data that represents the final
    charges owed to Amazon Web Services."""

    time_range: Optional[BillingViewSegmentTimeRange] = Field(default=UNSET, alias="timeRange")
    billing_transfer_account_id: Optional[str] = Field(default=UNSET, alias="billingTransferAccountId")
    """The billing transfer account ID. The response includes this field only when the caller is a billing transfer
    source account. The response omits this field for billing group billing views."""

    management_account_id: Optional[str] = Field(default=UNSET, alias="managementAccountId")
    """The management account ID of the organization. The response includes this field for organization member
    accounts."""

    billing_group_primary_account_id: Optional[str] = Field(default=UNSET, alias="billingGroupPrimaryAccountId")
    """The billing group primary account ID. The response includes this field for billing group members. Compare this
    value to your own account ID to determine whether you are the primary account."""


class BillingViewSegmentsListElementDict(TypedDict):
    domain: NotRequired[DomainOrStr]
    time_range: NotRequired[BillingViewSegmentTimeRangeDict]
    billing_transfer_account_id: NotRequired[str]
    management_account_id: NotRequired[str]
    billing_group_primary_account_id: NotRequired[str]
