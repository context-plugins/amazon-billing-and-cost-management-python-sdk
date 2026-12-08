from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDashboardsResourceNotFoundExceptionError(SdkBaseModel):
    message: str


class BcmDashboardsResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
