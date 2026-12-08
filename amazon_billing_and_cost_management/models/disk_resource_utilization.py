from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DiskResourceUtilization(SdkBaseModel):
    disk_read_ops_per_second: Optional[str] = Field(default=UNSET, alias="DiskReadOpsPerSecond")
    """The maximum number of read operations per second."""

    disk_write_ops_per_second: Optional[str] = Field(default=UNSET, alias="DiskWriteOpsPerSecond")
    """The maximum number of write operations per second."""

    disk_read_bytes_per_second: Optional[str] = Field(default=UNSET, alias="DiskReadBytesPerSecond")
    """The maximum read throughput operations per second."""

    disk_write_bytes_per_second: Optional[str] = Field(default=UNSET, alias="DiskWriteBytesPerSecond")
    """The maximum write throughput operations per second."""


class DiskResourceUtilizationDict(TypedDict):
    disk_read_ops_per_second: NotRequired[str]
    disk_write_ops_per_second: NotRequired[str]
    disk_read_bytes_per_second: NotRequired[str]
    disk_write_bytes_per_second: NotRequired[str]
