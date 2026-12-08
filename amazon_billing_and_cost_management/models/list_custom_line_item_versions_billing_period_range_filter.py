from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCustomLineItemVersionsBillingPeriodRangeFilter(SdkBaseModel):
    start_billing_period: Optional[str] = Field(default=UNSET, alias="StartBillingPeriod")
    """The inclusive start billing period that defines a billing period range where a custom line item version is
    applied."""

    end_billing_period: Optional[str] = Field(default=UNSET, alias="EndBillingPeriod")
    """The exclusive end billing period that defines a billing period range where a custom line item version is
    applied."""


class ListCustomLineItemVersionsBillingPeriodRangeFilterDict(TypedDict):
    start_billing_period: NotRequired[str]
    end_billing_period: NotRequired[str]
