from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .amount import Amount, AmountDict


class InvestmentRestriction(SdkBaseModel):
    amount: Amount


class InvestmentRestrictionDict(TypedDict):
    amount: AmountDict
