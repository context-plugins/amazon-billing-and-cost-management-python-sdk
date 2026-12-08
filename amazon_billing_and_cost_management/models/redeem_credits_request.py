from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RedeemCreditsRequest(SdkBaseModel):
    promo_code: str = Field(alias="promoCode")
    """The promotional credit code to redeem."""


class RedeemCreditsRequestDict(TypedDict):
    promo_code: str
