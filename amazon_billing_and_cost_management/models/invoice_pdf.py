from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .supplemental_document import SupplementalDocument, SupplementalDocumentDict


class InvoicePdf(SdkBaseModel):
    invoice_id: Optional[str] = Field(default=UNSET, alias="InvoiceId")
    """Your unique invoice ID."""

    document_url: Optional[str] = Field(default=UNSET, alias="DocumentUrl")
    """The pre-signed URL to download the invoice document."""

    document_url_expiration_date: Optional[str] = Field(default=UNSET, alias="DocumentUrlExpirationDate")
    """The pre-signed URL expiration date of the invoice document."""

    supplemental_documents: Optional[list[SupplementalDocument]] = Field(default=UNSET, alias="SupplementalDocuments")
    """List of supplemental documents associated with the invoice."""


class InvoicePdfDict(TypedDict):
    invoice_id: NotRequired[str]
    document_url: NotRequired[str]
    document_url_expiration_date: NotRequired[str]
    supplemental_documents: NotRequired[list[SupplementalDocumentDict]]
