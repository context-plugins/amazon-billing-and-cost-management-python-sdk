from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDashboardsConflictExceptionError(SdkBaseModel):
    message: str


class BcmDashboardsConflictExceptionErrorDict(TypedDict):
    message: str
