from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_group_definition import TypeGroupDefinitionOrStr


class GroupDefinitionAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    type_: Optional[TypeGroupDefinitionOrStr] = Field(default=UNSET, alias="Type")
    """The string that represents the type of group."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The string that represents a key for a specified group."""


class GroupDefinitionAwsCostExplorerServiceOperationsApiDict(TypedDict):
    type_: NotRequired[TypeGroupDefinitionOrStr]
    key: NotRequired[str]
