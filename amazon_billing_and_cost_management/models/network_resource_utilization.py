from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkResourceUtilization(SdkBaseModel):
    network_in_bytes_per_second: Optional[str] = Field(default=UNSET, alias="NetworkInBytesPerSecond")
    """The network inbound throughput utilization measured in Bytes per second (Bps)."""

    network_out_bytes_per_second: Optional[str] = Field(default=UNSET, alias="NetworkOutBytesPerSecond")
    """The network outbound throughput utilization measured in Bytes per second (Bps)."""

    network_packets_in_per_second: Optional[str] = Field(default=UNSET, alias="NetworkPacketsInPerSecond")
    """The network inbound packets that are measured in packets per second."""

    network_packets_out_per_second: Optional[str] = Field(default=UNSET, alias="NetworkPacketsOutPerSecond")
    """The network outbound packets that are measured in packets per second."""


class NetworkResourceUtilizationDict(TypedDict):
    network_in_bytes_per_second: NotRequired[str]
    network_out_bytes_per_second: NotRequired[str]
    network_packets_in_per_second: NotRequired[str]
    network_packets_out_per_second: NotRequired[str]
