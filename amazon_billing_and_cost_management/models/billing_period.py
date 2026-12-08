from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingPeriod(SdkBaseModel):
    year: int
    """The four-digit year of the billing period."""

    month: int
    """The month of the billing period as an integer between 1 and 12."""


class BillingPeriodDict(TypedDict):
    year: int
    month: int
