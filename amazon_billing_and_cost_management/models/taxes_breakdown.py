from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .taxes_breakdown_amount import TaxesBreakdownAmount, TaxesBreakdownAmountDict


class TaxesBreakdown(SdkBaseModel):
    breakdown: Optional[list[TaxesBreakdownAmount]] = Field(default=UNSET, alias="Breakdown")
    """A list of tax information."""

    total_amount: Optional[str] = Field(default=UNSET, alias="TotalAmount")
    """The total amount for your taxes."""


class TaxesBreakdownDict(TypedDict):
    breakdown: NotRequired[list[TaxesBreakdownAmountDict]]
    total_amount: NotRequired[str]
