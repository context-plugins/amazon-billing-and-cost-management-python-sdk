from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .monetary_amount import MonetaryAmount, MonetaryAmountDict


class ActivityReward(SdkBaseModel):
    """Exactly one member is set."""

    credit: Optional[MonetaryAmount] = UNSET


class ActivityRewardDict(TypedDict):
    credit: NotRequired[MonetaryAmountDict]
