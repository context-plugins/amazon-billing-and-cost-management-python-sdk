from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsDbInstanceStorageConfiguration(SdkBaseModel):
    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The storage type to associate with the DB instance."""

    allocated_storage_in_gb: Optional[float] = Field(default=UNSET, alias="allocatedStorageInGb")
    """The new amount of storage in GB to allocate for the DB instance."""

    iops: Optional[float] = UNSET
    """The amount of Provisioned IOPS (input/output operations per second) to be initially allocated for the DB
    instance."""

    storage_throughput: Optional[float] = Field(default=UNSET, alias="storageThroughput")
    """The storage throughput for the DB instance."""


class RdsDbInstanceStorageConfigurationDict(TypedDict):
    storage_type: NotRequired[str]
    allocated_storage_in_gb: NotRequired[float]
    iops: NotRequired[float]
    storage_throughput: NotRequired[float]
