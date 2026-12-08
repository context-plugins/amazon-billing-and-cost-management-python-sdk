from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_storage_performance_configuration import (
    BlockStoragePerformanceConfiguration,
    BlockStoragePerformanceConfigurationDict,
)
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class EbsVolumeConfiguration(SdkBaseModel):
    storage: Optional[StorageConfiguration] = UNSET
    performance: Optional[BlockStoragePerformanceConfiguration] = UNSET
    attachment_state: Optional[str] = Field(default=UNSET, alias="attachmentState")
    """The Amazon Elastic Block Store attachment state."""


class EbsVolumeConfigurationDict(TypedDict):
    storage: NotRequired[StorageConfigurationDict]
    performance: NotRequired[BlockStoragePerformanceConfigurationDict]
    attachment_state: NotRequired[str]
