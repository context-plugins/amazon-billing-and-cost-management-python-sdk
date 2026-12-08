from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fees_breakdown_amount import FeesBreakdownAmount, FeesBreakdownAmountDict


class FeesBreakdown(SdkBaseModel):
    breakdown: Optional[list[FeesBreakdownAmount]] = Field(default=UNSET, alias="Breakdown")
    """The list of fees information."""

    total_amount: Optional[str] = Field(default=UNSET, alias="TotalAmount")
    """The total amount of fees."""


class FeesBreakdownDict(TypedDict):
    breakdown: NotRequired[list[FeesBreakdownAmountDict]]
    total_amount: NotRequired[str]
