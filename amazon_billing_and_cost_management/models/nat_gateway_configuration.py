from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NatGatewayConfiguration(SdkBaseModel):
    active_connection_count: Optional[int] = Field(default=UNSET, alias="activeConnectionCount")
    """The number of active connections through the NAT Gateway."""

    packets_in_from_source: Optional[int] = Field(default=UNSET, alias="packetsInFromSource")
    """The number of packets received from the source through the NAT Gateway."""

    packets_in_from_destination: Optional[int] = Field(default=UNSET, alias="packetsInFromDestination")
    """The number of packets received from the destination through the NAT Gateway."""


class NatGatewayConfigurationDict(TypedDict):
    active_connection_count: NotRequired[int]
    packets_in_from_source: NotRequired[int]
    packets_in_from_destination: NotRequired[int]
