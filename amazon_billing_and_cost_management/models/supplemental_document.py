from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.document_type_supplemental_document import DocumentTypeSupplementalDocumentOrStr


class SupplementalDocument(SdkBaseModel):
    document_type: Optional[DocumentTypeSupplementalDocumentOrStr] = Field(default=UNSET, alias="DocumentType")
    """The type of supplemental document."""

    document_id: Optional[str] = Field(default=UNSET, alias="DocumentId")
    """The ID of the supplemental document."""

    document_url: Optional[str] = Field(default=UNSET, alias="DocumentUrl")
    """The pre-signed URL to download invoice supplemental document."""

    document_url_expiration_date: Optional[str] = Field(default=UNSET, alias="DocumentUrlExpirationDate")
    """The pre-signed URL expiration date of invoice supplemental document."""


class SupplementalDocumentDict(TypedDict):
    document_type: NotRequired[DocumentTypeSupplementalDocumentOrStr]
    document_id: NotRequired[str]
    document_url: NotRequired[str]
    document_url_expiration_date: NotRequired[str]
