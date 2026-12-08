from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_and_usage_query import CostAndUsageQuery, CostAndUsageQueryDict
from .reservation_coverage_query import ReservationCoverageQuery, ReservationCoverageQueryDict
from .reservation_utilization_query import ReservationUtilizationQuery, ReservationUtilizationQueryDict
from .savings_plans_coverage_query import SavingsPlansCoverageQuery, SavingsPlansCoverageQueryDict
from .savings_plans_utilization_query import SavingsPlansUtilizationQuery, SavingsPlansUtilizationQueryDict


class QueryParameters(SdkBaseModel):
    """Exactly one member is set."""

    cost_and_usage: Optional[CostAndUsageQuery] = Field(default=UNSET, alias="costAndUsage")
    savings_plans_coverage: Optional[SavingsPlansCoverageQuery] = Field(default=UNSET, alias="savingsPlansCoverage")
    savings_plans_utilization: Optional[SavingsPlansUtilizationQuery] = Field(
        default=UNSET, alias="savingsPlansUtilization"
    )
    reservation_coverage: Optional[ReservationCoverageQuery] = Field(default=UNSET, alias="reservationCoverage")
    reservation_utilization: Optional[ReservationUtilizationQuery] = Field(
        default=UNSET, alias="reservationUtilization"
    )


class QueryParametersDict(TypedDict):
    cost_and_usage: NotRequired[CostAndUsageQueryDict]
    savings_plans_coverage: NotRequired[SavingsPlansCoverageQueryDict]
    savings_plans_utilization: NotRequired[SavingsPlansUtilizationQueryDict]
    reservation_coverage: NotRequired[ReservationCoverageQueryDict]
    reservation_utilization: NotRequired[ReservationUtilizationQueryDict]
