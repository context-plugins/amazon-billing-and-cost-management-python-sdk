from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SavingsplansServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str


class SavingsplansServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
