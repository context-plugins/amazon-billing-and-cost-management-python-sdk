from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CostOptimizationHubThrottlingException(SdkBaseModel):
    message: Optional[str] = UNSET


class CostOptimizationHubThrottlingExceptionDict(TypedDict):
    message: NotRequired[str]
