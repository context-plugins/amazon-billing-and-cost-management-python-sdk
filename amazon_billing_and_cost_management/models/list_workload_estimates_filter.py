from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option_aws_cost_explorer_service_bill_estimate_api import (
    MatchOptionAwsCostExplorerServiceBillEstimateApiOrStr,
)
from .enums.name import NameOrStr


class ListWorkloadEstimatesFilter(SdkBaseModel):
    name: NameOrStr
    """The name of the filter attribute."""

    values: list[str]
    """The values to filter by."""

    match_option: Optional[MatchOptionAwsCostExplorerServiceBillEstimateApiOrStr] = Field(
        default=UNSET, alias="matchOption"
    )
    """The match option for the filter (e.g., equals, contains)."""


class ListWorkloadEstimatesFilterDict(TypedDict):
    name: NameOrStr
    values: list[str]
    match_option: NotRequired[MatchOptionAwsCostExplorerServiceBillEstimateApiOrStr]
