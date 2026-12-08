from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RecommendationDetailHourlyMetrics(SdkBaseModel):
    start_time: Optional[str] = Field(default=UNSET, alias="StartTime")
    estimated_on_demand_cost: Optional[str] = Field(default=UNSET, alias="EstimatedOnDemandCost")
    """The remaining On-Demand cost estimated to not be covered by the recommended Savings Plan, over the length of the
    lookback period."""

    current_coverage: Optional[str] = Field(default=UNSET, alias="CurrentCoverage")
    """The current amount of Savings Plans eligible usage that the Savings Plan covered."""

    estimated_coverage: Optional[str] = Field(default=UNSET, alias="EstimatedCoverage")
    """The estimated coverage amount based on the recommended Savings Plan."""

    estimated_new_commitment_utilization: Optional[str] = Field(
        default=UNSET, alias="EstimatedNewCommitmentUtilization"
    )
    """The estimated utilization for the recommended Savings Plan."""


class RecommendationDetailHourlyMetricsDict(TypedDict):
    start_time: NotRequired[str]
    estimated_on_demand_cost: NotRequired[str]
    current_coverage: NotRequired[str]
    estimated_coverage: NotRequired[str]
    estimated_new_commitment_utilization: NotRequired[str]
