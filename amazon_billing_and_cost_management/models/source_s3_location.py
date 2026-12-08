from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SourceS3Location(SdkBaseModel):
    bucket: str
    """The name of your Amazon S3 bucket that your tax document is located."""

    key: str
    """The object key of your tax document object in Amazon S3."""


class SourceS3LocationDict(TypedDict):
    bucket: str
    key: str
