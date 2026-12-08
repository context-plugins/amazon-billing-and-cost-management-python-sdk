from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SavingsplansServiceQuotaExceededException(SdkBaseModel):
    message: str


class SavingsplansServiceQuotaExceededExceptionDict(TypedDict):
    message: str
