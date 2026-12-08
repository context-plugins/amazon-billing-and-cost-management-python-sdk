from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Amount(SdkBaseModel):
    currency_code: str = Field(alias="currencyCode")
    """The ISO 4217 currency code for the amount (for example, USD)."""

    currency_amount: str = Field(alias="currencyAmount")
    """The amount as a decimal string (for example, "743.21"). Negative values represent credits that reduce a bill."""


class AmountDict(TypedDict):
    currency_code: str
    currency_amount: str
