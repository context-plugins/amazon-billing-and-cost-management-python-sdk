from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WorkloadEstimateUsageQuantity(SdkBaseModel):
    unit: Optional[str] = UNSET
    """The unit of measurement for the usage quantity."""

    amount: Optional[float] = UNSET
    """The numeric value of the usage quantity."""


class WorkloadEstimateUsageQuantityDict(TypedDict):
    unit: NotRequired[str]
    amount: NotRequired[float]
