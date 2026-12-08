from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlockStoragePerformanceConfiguration(SdkBaseModel):
    iops: Optional[float] = UNSET
    """The number of I/O operations per second."""

    throughput: Optional[float] = UNSET
    """The throughput that the volume supports."""


class BlockStoragePerformanceConfigurationDict(TypedDict):
    iops: NotRequired[float]
    throughput: NotRequired[float]
