from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FranceAdditionalInfo(SdkBaseModel):
    siren_number: str = Field(alias="sirenNumber")
    """The SIREN number for the company in France. Must be a 9-digit number."""

    e_invoice_routing_code: Optional[str] = Field(default=UNSET, alias="eInvoiceRoutingCode")
    """The routing code used for electronic invoicing (e-invoicing) for the company in France."""


class FranceAdditionalInfoDict(TypedDict):
    siren_number: str
    e_invoice_routing_code: NotRequired[str]
