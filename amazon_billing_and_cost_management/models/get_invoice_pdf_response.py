from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_pdf import InvoicePdf, InvoicePdfDict


class GetInvoicePdfResponse(SdkBaseModel):
    invoice_pdf: Optional[InvoicePdf] = Field(default=UNSET, alias="InvoicePDF")


class GetInvoicePdfResponseDict(TypedDict):
    invoice_pdf: NotRequired[InvoicePdfDict]
