from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDashboardsValidationException(SdkBaseModel):
    message: str


class BcmDashboardsValidationExceptionDict(TypedDict):
    message: str
