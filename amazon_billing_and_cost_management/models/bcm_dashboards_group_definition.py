from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_cost_explorer_service_dashboard_api import TypeAwsCostExplorerServiceDashboardApiOrStr


class BcmDashboardsGroupDefinition(SdkBaseModel):
    key: str
    """The key to use for grouping cost and usage data."""

    type_: Optional[TypeAwsCostExplorerServiceDashboardApiOrStr] = Field(default=UNSET, alias="type")
    """The type of grouping to apply."""


class BcmDashboardsGroupDefinitionDict(TypedDict):
    key: str
    type_: NotRequired[TypeAwsCostExplorerServiceDashboardApiOrStr]
