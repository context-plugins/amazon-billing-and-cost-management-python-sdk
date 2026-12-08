from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FreetierResourceNotFoundExceptionError(SdkBaseModel):
    message: str


class FreetierResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
