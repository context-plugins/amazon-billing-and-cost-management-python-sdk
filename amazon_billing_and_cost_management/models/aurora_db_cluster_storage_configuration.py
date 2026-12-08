from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuroraDbClusterStorageConfiguration(SdkBaseModel):
    storage_type: Optional[str] = Field(default=UNSET, alias="storageType")
    """The storage type to associate with the Aurora DB cluster."""


class AuroraDbClusterStorageConfigurationDict(TypedDict):
    storage_type: NotRequired[str]
