from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachmentUploadExceptionError(SdkBaseModel):
    message: str


class AttachmentUploadExceptionErrorDict(TypedDict):
    message: str
