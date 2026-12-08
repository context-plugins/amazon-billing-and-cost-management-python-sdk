from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDashboardsServiceQuotaExceededException(SdkBaseModel):
    message: str


class BcmDashboardsServiceQuotaExceededExceptionDict(TypedDict):
    message: str
