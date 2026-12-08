from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency import CurrencyOrStr


class CostAmount(SdkBaseModel):
    amount: Optional[float] = UNSET
    """The numeric value of the cost."""

    currency: Optional[CurrencyOrStr] = UNSET
    """The currency code for the cost amount."""


class CostAmountDict(TypedDict):
    amount: NotRequired[float]
    currency: NotRequired[CurrencyOrStr]
