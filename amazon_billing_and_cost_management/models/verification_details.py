from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tax_registration_document import TaxRegistrationDocument, TaxRegistrationDocumentDict


class VerificationDetails(SdkBaseModel):
    date_of_birth: Optional[str] = Field(default=UNSET, alias="dateOfBirth")
    """Date of birth to verify your submitted TRN. Use the YYYY-MM-DD format."""

    tax_registration_documents: Optional[list[TaxRegistrationDocument]] = Field(
        default=UNSET, alias="taxRegistrationDocuments"
    )
    """The tax registration document, which is required for specific countries such as Bangladesh, Kenya, South Korea
    and Spain."""


class VerificationDetailsDict(TypedDict):
    date_of_birth: NotRequired[str]
    tax_registration_documents: NotRequired[list[TaxRegistrationDocumentDict]]
