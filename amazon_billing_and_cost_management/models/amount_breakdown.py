from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .discounts_breakdown import DiscountsBreakdown, DiscountsBreakdownDict
from .fees_breakdown import FeesBreakdown, FeesBreakdownDict
from .taxes_breakdown import TaxesBreakdown, TaxesBreakdownDict


class AmountBreakdown(SdkBaseModel):
    sub_total_amount: Optional[str] = Field(default=UNSET, alias="SubTotalAmount")
    """The total of a set of the breakdown."""

    discounts: Optional[DiscountsBreakdown] = Field(default=UNSET, alias="Discounts")
    taxes: Optional[TaxesBreakdown] = Field(default=UNSET, alias="Taxes")
    fees: Optional[FeesBreakdown] = Field(default=UNSET, alias="Fees")


class AmountBreakdownDict(TypedDict):
    sub_total_amount: NotRequired[str]
    discounts: NotRequired[DiscountsBreakdownDict]
    taxes: NotRequired[TaxesBreakdownDict]
    fees: NotRequired[FeesBreakdownDict]
