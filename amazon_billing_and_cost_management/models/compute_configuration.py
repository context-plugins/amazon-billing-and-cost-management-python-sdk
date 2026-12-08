from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComputeConfiguration(SdkBaseModel):
    v_cpu: Optional[float] = Field(default=UNSET, alias="vCpu")
    """The number of vCPU cores in the resource."""

    memory_size_in_mb: Optional[int] = Field(default=UNSET, alias="memorySizeInMB")
    """The memory size of the resource."""

    architecture: Optional[str] = UNSET
    """The architecture of the resource."""

    platform: Optional[str] = UNSET
    """The platform of the resource. The platform is the specific combination of operating system, license model, and
    software on an instance."""


class ComputeConfigurationDict(TypedDict):
    v_cpu: NotRequired[float]
    memory_size_in_mb: NotRequired[int]
    architecture: NotRequired[str]
    platform: NotRequired[str]
