from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StorageConfiguration(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The storage type."""

    size_in_gb: Optional[float] = Field(default=UNSET, alias="sizeInGb")
    """The storage volume."""


class StorageConfigurationDict(TypedDict):
    type_: NotRequired[str]
    size_in_gb: NotRequired[float]
