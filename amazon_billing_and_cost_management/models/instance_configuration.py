from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceConfiguration(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The instance type of the configuration."""


class InstanceConfigurationDict(TypedDict):
    type_: NotRequired[str]
