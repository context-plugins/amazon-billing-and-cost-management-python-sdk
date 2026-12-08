from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingPeriodRange(SdkBaseModel):
    inclusive_start_billing_period: str = Field(alias="InclusiveStartBillingPeriod")
    """The inclusive start billing period that defines a billing period range for the margin summary."""

    exclusive_end_billing_period: str = Field(alias="ExclusiveEndBillingPeriod")
    """The exclusive end billing period that defines a billing period range for the margin summary. For example, if you
    choose a billing period that starts in October 2023 and ends in December 2023, the margin summary will only include
    data from October 2023 and November 2023."""


class BillingPeriodRangeDict(TypedDict):
    inclusive_start_billing_period: str
    exclusive_end_billing_period: str
