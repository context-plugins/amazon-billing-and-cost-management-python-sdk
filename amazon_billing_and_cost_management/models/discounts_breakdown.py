from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .discounts_breakdown_amount import DiscountsBreakdownAmount, DiscountsBreakdownAmountDict


class DiscountsBreakdown(SdkBaseModel):
    breakdown: Optional[list[DiscountsBreakdownAmount]] = Field(default=UNSET, alias="Breakdown")
    """The list of discounts information."""

    total_amount: Optional[str] = Field(default=UNSET, alias="TotalAmount")
    """The discount's total amount."""


class DiscountsBreakdownDict(TypedDict):
    breakdown: NotRequired[list[DiscountsBreakdownAmountDict]]
    total_amount: NotRequired[str]
