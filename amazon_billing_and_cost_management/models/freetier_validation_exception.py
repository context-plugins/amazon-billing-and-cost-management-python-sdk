from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FreetierValidationException(SdkBaseModel):
    message: str


class FreetierValidationExceptionDict(TypedDict):
    message: str
