from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInvoicePdfRequest(SdkBaseModel):
    invoice_id: str = Field(alias="InvoiceId")
    """Your unique invoice ID."""


class GetInvoicePdfRequestDict(TypedDict):
    invoice_id: str
