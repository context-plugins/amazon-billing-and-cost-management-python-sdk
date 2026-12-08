from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvoicingServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str


class InvoicingServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
