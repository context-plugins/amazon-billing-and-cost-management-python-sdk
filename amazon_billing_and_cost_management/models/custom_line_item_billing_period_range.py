from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomLineItemBillingPeriodRange(SdkBaseModel):
    inclusive_start_billing_period: str = Field(alias="InclusiveStartBillingPeriod")
    """The inclusive start billing period that defines a billing period range where a custom line is applied."""

    exclusive_end_billing_period: Optional[str] = Field(default=UNSET, alias="ExclusiveEndBillingPeriod")
    """The inclusive end billing period that defines a billing period range where a custom line is applied."""


class CustomLineItemBillingPeriodRangeDict(TypedDict):
    inclusive_start_billing_period: str
    exclusive_end_billing_period: NotRequired[str]
