from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingBillingViewHealthStatusExceptionError(SdkBaseModel):
    message: str


class BillingBillingViewHealthStatusExceptionErrorDict(TypedDict):
    message: str
