from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.key_aws_cost_explorer_service_operations_api import KeyAwsCostExplorerServiceOperationsApiOrStr
from .enums.match_option_aws_cost_explorer_service_operations_api import (
    MatchOptionAwsCostExplorerServiceOperationsApiOrStr,
)


class ActionFilter(SdkBaseModel):
    key: KeyAwsCostExplorerServiceOperationsApiOrStr
    """The category to filter on. Valid values are FEATURE for feature type, SEVERITY for severity level, and TYPE for
    recommendation type."""

    match_option: MatchOptionAwsCostExplorerServiceOperationsApiOrStr = Field(alias="matchOption")
    """Specifies how to apply the filter. Use EQUALS to include matching results or NOT_EQUALS to exclude matching
    results."""

    values: list[str]
    """One or more values to match against the specified key."""


class ActionFilterDict(TypedDict):
    key: KeyAwsCostExplorerServiceOperationsApiOrStr
    match_option: MatchOptionAwsCostExplorerServiceOperationsApiOrStr
    values: list[str]
