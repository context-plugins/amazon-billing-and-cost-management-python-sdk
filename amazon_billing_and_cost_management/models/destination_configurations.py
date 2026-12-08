from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .s3_destination import S3Destination, S3DestinationDict


class DestinationConfigurations(SdkBaseModel):
    s3_destination: S3Destination = Field(alias="S3Destination")


class DestinationConfigurationsDict(TypedDict):
    s3_destination: S3DestinationDict
