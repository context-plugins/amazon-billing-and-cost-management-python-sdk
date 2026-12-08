from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvoicingBillingPeriod(SdkBaseModel):
    month: int = Field(alias="Month")
    """The billing period month."""

    year: int = Field(alias="Year")
    """The billing period year."""


class InvoicingBillingPeriodDict(TypedDict):
    month: int
    year: int
