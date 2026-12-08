from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTaxRegistrationDocumentResponse(SdkBaseModel):
    destination_file_path: Optional[str] = Field(default=UNSET, alias="destinationFilePath")
    """The file path of the Amazon S3 bucket where you want to download your tax document to."""

    presigned_s3_url: Optional[str] = Field(default=UNSET, alias="presignedS3Url")
    """The Amazon S3 presigned URL of the tax registration document."""


class GetTaxRegistrationDocumentResponseDict(TypedDict):
    destination_file_path: NotRequired[str]
    presigned_s3_url: NotRequired[str]
