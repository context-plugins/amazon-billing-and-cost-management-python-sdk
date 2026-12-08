from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BillingBillingViewHealthStatusException(SdkBaseModel):
    message: str


class BillingBillingViewHealthStatusExceptionDict(TypedDict):
    message: str
