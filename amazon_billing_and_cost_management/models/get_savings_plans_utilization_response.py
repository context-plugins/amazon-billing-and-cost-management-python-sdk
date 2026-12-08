from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_utilization_aggregates import (
    SavingsPlansUtilizationAggregates,
    SavingsPlansUtilizationAggregatesDict,
)
from .savings_plans_utilization_by_time import SavingsPlansUtilizationByTime, SavingsPlansUtilizationByTimeDict


class GetSavingsPlansUtilizationResponse(SdkBaseModel):
    savings_plans_utilizations_by_time: Optional[list[SavingsPlansUtilizationByTime]] = Field(
        default=UNSET, alias="SavingsPlansUtilizationsByTime"
    )
    """The amount of cost/commitment that you used your Savings Plans. You can use it to specify date ranges."""

    total: SavingsPlansUtilizationAggregates = Field(alias="Total")


class GetSavingsPlansUtilizationResponseDict(TypedDict):
    savings_plans_utilizations_by_time: NotRequired[list[SavingsPlansUtilizationByTimeDict]]
    total: SavingsPlansUtilizationAggregatesDict
