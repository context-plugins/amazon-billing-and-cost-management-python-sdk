from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvoicingServiceQuotaExceededException(SdkBaseModel):
    message: str


class InvoicingServiceQuotaExceededExceptionDict(TypedDict):
    message: str
