from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttachmentUploadException(SdkBaseModel):
    message: str


class AttachmentUploadExceptionDict(TypedDict):
    message: str
