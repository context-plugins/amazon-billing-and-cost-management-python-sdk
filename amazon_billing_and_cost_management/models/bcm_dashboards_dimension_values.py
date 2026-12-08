from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_aws_cost_explorer_service_dashboard_api import KeyAwsCostExplorerServiceDashboardApiOrStr
from .enums.match_option import MatchOptionOrStr


class BcmDashboardsDimensionValues(SdkBaseModel):
    key: KeyAwsCostExplorerServiceDashboardApiOrStr
    """The key of the dimension to filter on (for example, SERVICE, USAGE_TYPE, or OPERATION)."""

    values: list[str]
    """The values to match for the specified dimension key."""

    match_options: Optional[list[MatchOptionOrStr]] = Field(default=UNSET, alias="matchOptions")
    """The match options for dimension values, such as EQUALS, CONTAINS, STARTS_WITH, or ENDS_WITH."""


class BcmDashboardsDimensionValuesDict(TypedDict):
    key: KeyAwsCostExplorerServiceDashboardApiOrStr
    values: list[str]
    match_options: NotRequired[list[MatchOptionOrStr]]
