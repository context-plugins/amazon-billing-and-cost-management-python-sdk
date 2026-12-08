from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FreetierValidationExceptionError(SdkBaseModel):
    message: str


class FreetierValidationExceptionErrorDict(TypedDict):
    message: str
