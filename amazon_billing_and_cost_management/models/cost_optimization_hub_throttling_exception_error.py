from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CostOptimizationHubThrottlingExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class CostOptimizationHubThrottlingExceptionErrorDict(TypedDict):
    message: NotRequired[str]
