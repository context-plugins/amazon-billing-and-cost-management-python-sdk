from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_line_item_billing_period_range import (
    CustomLineItemBillingPeriodRange,
    CustomLineItemBillingPeriodRangeDict,
)
from .update_custom_line_item_charge_details import (
    UpdateCustomLineItemChargeDetails,
    UpdateCustomLineItemChargeDetailsDict,
)


class UpdateCustomLineItemRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN of the custom line item to be updated."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The new name for the custom line item."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The new line item description of the custom line item."""

    charge_details: Optional[UpdateCustomLineItemChargeDetails] = Field(default=UNSET, alias="ChargeDetails")
    billing_period_range: Optional[CustomLineItemBillingPeriodRange] = Field(default=UNSET, alias="BillingPeriodRange")


class UpdateCustomLineItemRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    charge_details: NotRequired[UpdateCustomLineItemChargeDetailsDict]
    billing_period_range: NotRequired[CustomLineItemBillingPeriodRangeDict]
