from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_output_configurations import S3OutputConfigurations, S3OutputConfigurationsDict


class S3Destination(SdkBaseModel):
    s3_bucket: str = Field(alias="S3Bucket")
    """The name of the Amazon S3 bucket used as the destination of a data export file."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="S3BucketOwner")
    """The Amazon Web Services account ID that owns the S3 bucket used as the destination for the data export."""

    s3_prefix: str = Field(alias="S3Prefix")
    """The S3 path prefix you want prepended to the name of your data export."""

    s3_region: str = Field(alias="S3Region")
    """The S3 bucket Region."""

    s3_output_configurations: S3OutputConfigurations = Field(alias="S3OutputConfigurations")


class S3DestinationDict(TypedDict):
    s3_bucket: str
    s3_bucket_owner: NotRequired[str]
    s3_prefix: str
    s3_region: str
    s3_output_configurations: S3OutputConfigurationsDict
