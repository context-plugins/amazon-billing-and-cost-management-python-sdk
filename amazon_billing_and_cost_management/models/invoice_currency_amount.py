from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amount_breakdown import AmountBreakdown, AmountBreakdownDict
from .currency_exchange_details import CurrencyExchangeDetails, CurrencyExchangeDetailsDict


class InvoiceCurrencyAmount(SdkBaseModel):
    total_amount: Optional[str] = Field(default=UNSET, alias="TotalAmount")
    """The invoice currency amount."""

    total_amount_before_tax: Optional[str] = Field(default=UNSET, alias="TotalAmountBeforeTax")
    """Details about the invoice total amount before tax."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency dominion of the invoice document."""

    amount_breakdown: Optional[AmountBreakdown] = Field(default=UNSET, alias="AmountBreakdown")
    currency_exchange_details: Optional[CurrencyExchangeDetails] = Field(default=UNSET, alias="CurrencyExchangeDetails")


class InvoiceCurrencyAmountDict(TypedDict):
    total_amount: NotRequired[str]
    total_amount_before_tax: NotRequired[str]
    currency_code: NotRequired[str]
    amount_breakdown: NotRequired[AmountBreakdownDict]
    currency_exchange_details: NotRequired[CurrencyExchangeDetailsDict]
