from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiscountsBreakdownAmount(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The list of discounts information."""

    amount: Optional[str] = Field(default=UNSET, alias="Amount")
    """The discounted amount."""

    rate: Optional[str] = Field(default=UNSET, alias="Rate")
    """The details for the discount rate.."""


class DiscountsBreakdownAmountDict(TypedDict):
    description: NotRequired[str]
    amount: NotRequired[str]
    rate: NotRequired[str]
