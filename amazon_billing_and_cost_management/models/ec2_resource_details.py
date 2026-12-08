from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2ResourceDetails(SdkBaseModel):
    hourly_on_demand_rate: Optional[str] = Field(default=UNSET, alias="HourlyOnDemandRate")
    """The hourly public On-Demand rate for the instance type."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The type of Amazon Web Services instance."""

    platform: Optional[str] = Field(default=UNSET, alias="Platform")
    """The platform of the Amazon Web Services instance. The platform is the specific combination of operating system,
    license model, and software on an instance."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region of the instance."""

    sku: Optional[str] = Field(default=UNSET, alias="Sku")
    """The SKU of the product."""

    memory: Optional[str] = Field(default=UNSET, alias="Memory")
    """The memory capacity of the Amazon Web Services instance."""

    network_performance: Optional[str] = Field(default=UNSET, alias="NetworkPerformance")
    """The network performance capacity of the Amazon Web Services instance."""

    storage: Optional[str] = Field(default=UNSET, alias="Storage")
    """The disk storage of the Amazon Web Services instance. This doesn't include EBS storage."""

    vcpu: Optional[str] = Field(default=UNSET, alias="Vcpu")
    """The number of VCPU cores in the Amazon Web Services instance type."""


class Ec2ResourceDetailsDict(TypedDict):
    hourly_on_demand_rate: NotRequired[str]
    instance_type: NotRequired[str]
    platform: NotRequired[str]
    region: NotRequired[str]
    sku: NotRequired[str]
    memory: NotRequired[str]
    network_performance: NotRequired[str]
    storage: NotRequired[str]
    vcpu: NotRequired[str]
