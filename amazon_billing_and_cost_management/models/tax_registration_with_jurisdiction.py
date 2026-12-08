from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_info_response import AdditionalInfoResponse, AdditionalInfoResponseDict
from .enums.registration_type import RegistrationTypeOrStr
from .enums.sector import SectorOrStr
from .enums.status_aws_cost_explorer_service_operations_api import StatusAwsCostExplorerServiceOperationsApiOrStr
from .jurisdiction import Jurisdiction, JurisdictionDict
from .tax_document_metadata import TaxDocumentMetadata, TaxDocumentMetadataDict
from .tax_registration_status_reason import TaxRegistrationStatusReason, TaxRegistrationStatusReasonDict


class TaxRegistrationWithJurisdiction(SdkBaseModel):
    registration_id: str = Field(alias="registrationId")
    """Your tax registration unique identifier."""

    registration_type: RegistrationTypeOrStr = Field(alias="registrationType")
    """The type of your tax registration. This can be either VAT or GST."""

    legal_name: str = Field(alias="legalName")
    """The legal name associated with your TRN information."""

    status: StatusAwsCostExplorerServiceOperationsApiOrStr
    """The status of your TRN. This can be either Verified, Pending, Deleted, or Rejected. If the status is Rejected,
    see statusReason for the reason."""

    sector: Optional[SectorOrStr] = UNSET
    """The industry that describes your business. For business-to-business (B2B) customers, specify Business. For
    business-to-consumer (B2C) customers, specify Individual. For business-to-government (B2G), specify Government.Note
    that certain values may not applicable for the request country. Please refer to country specific information in API
    document."""

    tax_document_metadatas: Optional[list[TaxDocumentMetadata]] = Field(default=UNSET, alias="taxDocumentMetadatas")
    """The metadata for your tax document."""

    certified_email_id: Optional[str] = Field(default=UNSET, alias="certifiedEmailId")
    """The email address to receive VAT invoices."""

    additional_tax_information: Optional[AdditionalInfoResponse] = Field(
        default=UNSET, alias="additionalTaxInformation"
    )
    status_reason: Optional[TaxRegistrationStatusReason] = Field(default=UNSET, alias="statusReason")
    jurisdiction: Jurisdiction


class TaxRegistrationWithJurisdictionDict(TypedDict):
    registration_id: str
    registration_type: RegistrationTypeOrStr
    legal_name: str
    status: StatusAwsCostExplorerServiceOperationsApiOrStr
    sector: NotRequired[SectorOrStr]
    tax_document_metadatas: NotRequired[list[TaxDocumentMetadataDict]]
    certified_email_id: NotRequired[str]
    additional_tax_information: NotRequired[AdditionalInfoResponseDict]
    status_reason: NotRequired[TaxRegistrationStatusReasonDict]
    jurisdiction: JurisdictionDict
