from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_difference import CostDifference, CostDifferenceDict


class BillEstimateCostSummary(SdkBaseModel):
    total_cost_difference: Optional[CostDifference] = Field(default=UNSET, alias="totalCostDifference")
    service_cost_differences: Optional[dict[str, CostDifference]] = Field(default=UNSET, alias="serviceCostDifferences")
    """A breakdown of cost differences by Amazon Web Services service."""


class BillEstimateCostSummaryDict(TypedDict):
    total_cost_difference: NotRequired[CostDifferenceDict]
    service_cost_differences: NotRequired[dict[str, CostDifferenceDict]]
