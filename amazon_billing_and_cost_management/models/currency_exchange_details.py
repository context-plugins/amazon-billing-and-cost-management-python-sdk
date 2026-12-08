from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CurrencyExchangeDetails(SdkBaseModel):
    source_currency_code: Optional[str] = Field(default=UNSET, alias="SourceCurrencyCode")
    """The exchange source currency."""

    target_currency_code: Optional[str] = Field(default=UNSET, alias="TargetCurrencyCode")
    """The exchange target currency."""

    rate: Optional[str] = Field(default=UNSET, alias="Rate")
    """The currency exchange rate."""


class CurrencyExchangeDetailsDict(TypedDict):
    source_currency_code: NotRequired[str]
    target_currency_code: NotRequired[str]
    rate: NotRequired[str]
