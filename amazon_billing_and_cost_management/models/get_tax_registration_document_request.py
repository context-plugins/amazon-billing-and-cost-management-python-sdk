from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_s3_location import DestinationS3Location, DestinationS3LocationDict
from .tax_document_metadata import TaxDocumentMetadata, TaxDocumentMetadataDict


class GetTaxRegistrationDocumentRequest(SdkBaseModel):
    destination_s3_location: Optional[DestinationS3Location] = Field(default=UNSET, alias="destinationS3Location")
    tax_document_metadata: TaxDocumentMetadata = Field(alias="taxDocumentMetadata")


class GetTaxRegistrationDocumentRequestDict(TypedDict):
    destination_s3_location: NotRequired[DestinationS3LocationDict]
    tax_document_metadata: TaxDocumentMetadataDict
