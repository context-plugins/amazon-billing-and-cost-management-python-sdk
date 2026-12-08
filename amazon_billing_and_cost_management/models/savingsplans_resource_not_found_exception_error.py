from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SavingsplansResourceNotFoundExceptionError(SdkBaseModel):
    message: str


class SavingsplansResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
