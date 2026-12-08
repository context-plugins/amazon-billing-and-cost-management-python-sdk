from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EbsResourceUtilization(SdkBaseModel):
    ebs_read_ops_per_second: Optional[str] = Field(default=UNSET, alias="EbsReadOpsPerSecond")
    """The maximum number of read operations per second."""

    ebs_write_ops_per_second: Optional[str] = Field(default=UNSET, alias="EbsWriteOpsPerSecond")
    """The maximum number of write operations per second."""

    ebs_read_bytes_per_second: Optional[str] = Field(default=UNSET, alias="EbsReadBytesPerSecond")
    """The maximum size of read operations per second"""

    ebs_write_bytes_per_second: Optional[str] = Field(default=UNSET, alias="EbsWriteBytesPerSecond")
    """The maximum size of write operations per second."""


class EbsResourceUtilizationDict(TypedDict):
    ebs_read_ops_per_second: NotRequired[str]
    ebs_write_ops_per_second: NotRequired[str]
    ebs_read_bytes_per_second: NotRequired[str]
    ebs_write_bytes_per_second: NotRequired[str]
