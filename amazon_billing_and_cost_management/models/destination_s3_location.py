from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DestinationS3Location(SdkBaseModel):
    bucket: str
    """The name of your Amazon S3 bucket that you specify to download your tax documents to."""

    prefix: Optional[str] = UNSET
    """The Amazon S3 object prefix that you specify for your tax document file."""


class DestinationS3LocationDict(TypedDict):
    bucket: str
    prefix: NotRequired[str]
