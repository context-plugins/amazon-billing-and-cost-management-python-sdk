from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_cost_explorer_service_cost_and_usage_api import TypeAwsCostExplorerServiceCostAndUsageApiOrStr


class GroupDefinition(SdkBaseModel):
    type_: Optional[TypeAwsCostExplorerServiceCostAndUsageApiOrStr] = Field(default=UNSET, alias="Type")
    """The string that represents the type of group."""

    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The string that represents a key for a specified group."""


class GroupDefinitionDict(TypedDict):
    type_: NotRequired[TypeAwsCostExplorerServiceCostAndUsageApiOrStr]
    key: NotRequired[str]
