from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TaxDocumentMetadata(SdkBaseModel):
    tax_document_access_token: str = Field(alias="taxDocumentAccessToken")
    """The tax document access token, which contains information that the Tax Settings API uses to locate the tax
    document. If you update your tax registration, the existing taxDocumentAccessToken won't be valid. To get the latest
    token, call the GetTaxRegistration or ListTaxRegistrations API operation. This token is valid for 24 hours."""

    tax_document_name: str = Field(alias="taxDocumentName")
    """The name of your tax document."""


class TaxDocumentMetadataDict(TypedDict):
    tax_document_access_token: str
    tax_document_name: str
