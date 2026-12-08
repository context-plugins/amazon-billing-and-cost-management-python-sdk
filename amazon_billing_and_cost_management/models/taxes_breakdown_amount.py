from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TaxesBreakdownAmount(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The details of the taxes."""

    amount: Optional[str] = Field(default=UNSET, alias="Amount")
    """The tax amount."""

    rate: Optional[str] = Field(default=UNSET, alias="Rate")
    """The details of the tax rate."""


class TaxesBreakdownAmountDict(TypedDict):
    description: NotRequired[str]
    amount: NotRequired[str]
    rate: NotRequired[str]
