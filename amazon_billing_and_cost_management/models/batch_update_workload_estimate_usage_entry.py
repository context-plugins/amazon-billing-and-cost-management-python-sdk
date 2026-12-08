from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchUpdateWorkloadEstimateUsageEntry(SdkBaseModel):
    id: str
    """The unique identifier of the usage estimate to update."""

    group: Optional[str] = UNSET
    """The updated group identifier for the usage estimate."""

    amount: Optional[float] = UNSET
    """The updated estimated usage amount."""


class BatchUpdateWorkloadEstimateUsageEntryDict(TypedDict):
    id: str
    group: NotRequired[str]
    amount: NotRequired[float]
