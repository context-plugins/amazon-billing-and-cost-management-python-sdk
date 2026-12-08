from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_view_health_status import BillingViewHealthStatus, BillingViewHealthStatusDict
from .enums.billing_view_type_billing_view_list_element import BillingViewTypeBillingViewListElementOrStr


class BillingViewListElement(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    name: Optional[str] = UNSET
    """A list of names of the Billing view."""

    description: Optional[str] = UNSET
    """The description of the billing view."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="ownerAccountId")
    """The list of owners of the Billing view."""

    source_account_id: Optional[str] = Field(default=UNSET, alias="sourceAccountId")
    """The Amazon Web Services account ID that owns the source billing view, if this is a derived billing view."""

    billing_view_type: Optional[BillingViewTypeBillingViewListElementOrStr] = Field(
        default=UNSET, alias="billingViewType"
    )
    """The type of billing view."""

    health_status: Optional[BillingViewHealthStatus] = Field(default=UNSET, alias="healthStatus")


class BillingViewListElementDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    owner_account_id: NotRequired[str]
    source_account_id: NotRequired[str]
    billing_view_type: NotRequired[BillingViewTypeBillingViewListElementOrStr]
    health_status: NotRequired[BillingViewHealthStatusDict]
