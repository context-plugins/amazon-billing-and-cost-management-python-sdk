from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FeesBreakdownAmount(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The list of fees information."""

    amount: Optional[str] = Field(default=UNSET, alias="Amount")
    """The fee amount."""

    rate: Optional[str] = Field(default=UNSET, alias="Rate")
    """Details about the rate amount."""


class FeesBreakdownAmountDict(TypedDict):
    description: NotRequired[str]
    amount: NotRequired[str]
    rate: NotRequired[str]
