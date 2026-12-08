from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_line_item_billing_period_range import (
    CustomLineItemBillingPeriodRange,
    CustomLineItemBillingPeriodRangeDict,
)


class DeleteCustomLineItemRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The ARN of the custom line item to be deleted."""

    billing_period_range: Optional[CustomLineItemBillingPeriodRange] = Field(default=UNSET, alias="BillingPeriodRange")


class DeleteCustomLineItemRequestDict(TypedDict):
    arn: str
    billing_period_range: NotRequired[CustomLineItemBillingPeriodRangeDict]
