from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmDashboardsResourceNotFoundException(SdkBaseModel):
    message: str


class BcmDashboardsResourceNotFoundExceptionDict(TypedDict):
    message: str
