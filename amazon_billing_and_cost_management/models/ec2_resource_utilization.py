from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disk_resource_utilization import DiskResourceUtilization, DiskResourceUtilizationDict
from .ebs_resource_utilization import EbsResourceUtilization, EbsResourceUtilizationDict
from .network_resource_utilization import NetworkResourceUtilization, NetworkResourceUtilizationDict


class Ec2ResourceUtilization(SdkBaseModel):
    max_cpu_utilization_percentage: Optional[str] = Field(default=UNSET, alias="MaxCpuUtilizationPercentage")
    """The maximum observed or expected CPU utilization of the instance."""

    max_memory_utilization_percentage: Optional[str] = Field(default=UNSET, alias="MaxMemoryUtilizationPercentage")
    """The maximum observed or expected memory utilization of the instance."""

    max_storage_utilization_percentage: Optional[str] = Field(default=UNSET, alias="MaxStorageUtilizationPercentage")
    """The maximum observed or expected storage utilization of the instance. This doesn't include EBS storage."""

    ebs_resource_utilization: Optional[EbsResourceUtilization] = Field(default=UNSET, alias="EBSResourceUtilization")
    disk_resource_utilization: Optional[DiskResourceUtilization] = Field(default=UNSET, alias="DiskResourceUtilization")
    network_resource_utilization: Optional[NetworkResourceUtilization] = Field(
        default=UNSET, alias="NetworkResourceUtilization"
    )


class Ec2ResourceUtilizationDict(TypedDict):
    max_cpu_utilization_percentage: NotRequired[str]
    max_memory_utilization_percentage: NotRequired[str]
    max_storage_utilization_percentage: NotRequired[str]
    ebs_resource_utilization: NotRequired[EbsResourceUtilizationDict]
    disk_resource_utilization: NotRequired[DiskResourceUtilizationDict]
    network_resource_utilization: NotRequired[NetworkResourceUtilizationDict]
