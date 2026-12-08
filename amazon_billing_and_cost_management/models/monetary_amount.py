from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MonetaryAmount(SdkBaseModel):
    amount: float
    """The aggregated monetary amount of credits earned."""

    unit: Literal["USD"] = "USD"
    """The unit that the monetary amount is given in."""


class MonetaryAmountDict(TypedDict):
    amount: float
    unit: Literal["USD"]
