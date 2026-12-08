from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDashboardsConflictException(SdkBaseModel):
    message: str


class BcmDashboardsConflictExceptionDict(TypedDict):
    message: str
