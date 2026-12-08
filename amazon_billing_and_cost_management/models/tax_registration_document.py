from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_s3_location import SourceS3Location, SourceS3LocationDict
from .tax_registration_doc_file import TaxRegistrationDocFile, TaxRegistrationDocFileDict


class TaxRegistrationDocument(SdkBaseModel):
    s3_location: Optional[SourceS3Location] = Field(default=UNSET, alias="s3Location")
    file: Optional[TaxRegistrationDocFile] = UNSET


class TaxRegistrationDocumentDict(TypedDict):
    s3_location: NotRequired[SourceS3LocationDict]
    file: NotRequired[TaxRegistrationDocFileDict]
