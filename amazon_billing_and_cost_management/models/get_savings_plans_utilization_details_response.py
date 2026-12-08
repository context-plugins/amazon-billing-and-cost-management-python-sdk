from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .savings_plans_utilization_aggregates import (
    SavingsPlansUtilizationAggregates,
    SavingsPlansUtilizationAggregatesDict,
)
from .savings_plans_utilization_detail import SavingsPlansUtilizationDetail, SavingsPlansUtilizationDetailDict


class GetSavingsPlansUtilizationDetailsResponse(SdkBaseModel):
    savings_plans_utilization_details: list[SavingsPlansUtilizationDetail] = Field(
        alias="SavingsPlansUtilizationDetails"
    )
    """Retrieves a single daily or monthly Savings Plans utilization rate and details for your account."""

    total: Optional[SavingsPlansUtilizationAggregates] = Field(default=UNSET, alias="Total")
    time_period: DateInterval = Field(alias="TimePeriod")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class GetSavingsPlansUtilizationDetailsResponseDict(TypedDict):
    savings_plans_utilization_details: list[SavingsPlansUtilizationDetailDict]
    total: NotRequired[SavingsPlansUtilizationAggregatesDict]
    time_period: DateIntervalDict
    next_token: NotRequired[str]
