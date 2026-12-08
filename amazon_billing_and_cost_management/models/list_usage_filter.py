from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option_aws_cost_explorer_service_bill_estimate_api import (
    MatchOptionAwsCostExplorerServiceBillEstimateApiOrStr,
)
from .enums.name_aws_cost_explorer_service_bill_scenario_usage_modification_api import (
    NameAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr,
)


class ListUsageFilter(SdkBaseModel):
    name: NameAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr
    """The name of the filter attribute."""

    values: list[str]
    """The values to filter by."""

    match_option: Optional[MatchOptionAwsCostExplorerServiceBillEstimateApiOrStr] = Field(
        default=UNSET, alias="matchOption"
    )
    """The match option for the filter (e.g., equals, contains)."""


class ListUsageFilterDict(TypedDict):
    name: NameAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr
    values: list[str]
    match_option: NotRequired[MatchOptionAwsCostExplorerServiceBillEstimateApiOrStr]
