from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_comparison_driver import CostComparisonDriver, CostComparisonDriverDict


class GetCostComparisonDriversResponse(SdkBaseModel):
    cost_comparison_drivers: Optional[list[CostComparisonDriver]] = Field(default=UNSET, alias="CostComparisonDrivers")
    """An array of comparison results showing factors that drive significant cost differences between BaselineTimePeriod
    and ComparisonTimePeriod."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of paginated results."""


class GetCostComparisonDriversResponseDict(TypedDict):
    cost_comparison_drivers: NotRequired[list[CostComparisonDriverDict]]
    next_page_token: NotRequired[str]
