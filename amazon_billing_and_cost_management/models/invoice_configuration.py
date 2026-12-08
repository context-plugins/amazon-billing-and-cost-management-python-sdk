from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attachment_type import AttachmentTypeOrStr
from .enums.document_type_invoice_configuration import DocumentTypeInvoiceConfigurationOrStr


class InvoiceConfiguration(SdkBaseModel):
    document_types: Optional[list[DocumentTypeInvoiceConfigurationOrStr]] = Field(default=UNSET, alias="DocumentTypes")
    """The e-invoice document types supported by the procurement portal."""

    attachment_types: Optional[list[AttachmentTypeOrStr]] = Field(default=UNSET, alias="AttachmentTypes")
    """The attachment types supported by the procurement portal for e-invoice delivery."""


class InvoiceConfigurationDict(TypedDict):
    document_types: NotRequired[list[DocumentTypeInvoiceConfigurationOrStr]]
    attachment_types: NotRequired[list[AttachmentTypeOrStr]]
