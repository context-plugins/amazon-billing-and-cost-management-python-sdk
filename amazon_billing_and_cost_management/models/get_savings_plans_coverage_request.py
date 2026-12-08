from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.granularity_get_savings_plans_coverage_request import GranularityGetSavingsPlansCoverageRequestOrStr
from .expression import Expression, ExpressionDict
from .group_definition_aws_cost_explorer_service_operations_api import (
    GroupDefinitionAwsCostExplorerServiceOperationsApi,
    GroupDefinitionAwsCostExplorerServiceOperationsApiDict,
)
from .sort_definition import SortDefinition, SortDefinitionDict


class GetSavingsPlansCoverageRequest(SdkBaseModel):
    time_period: DateInterval = Field(alias="TimePeriod")
    group_by: Optional[list[GroupDefinitionAwsCostExplorerServiceOperationsApi]] = Field(default=UNSET, alias="GroupBy")
    """You can group the data using the attributes INSTANCE_FAMILY, REGION, or SERVICE."""

    granularity: Optional[GranularityGetSavingsPlansCoverageRequestOrStr] = Field(default=UNSET, alias="Granularity")
    """The granularity of the Amazon Web Services cost data for your Savings Plans. Granularity can't be set if GroupBy
    is set. The GetSavingsPlansCoverage operation supports only DAILY and MONTHLY granularities."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    metrics: Optional[list[str]] = Field(default=UNSET, alias="Metrics")
    """The measurement that you want your Savings Plans coverage reported in. The only valid value is
    SpendCoveredBySavingsPlans."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of items to be returned in a response. The default is 20, with a minimum value of 1."""

    sort_by: Optional[SortDefinition] = Field(default=UNSET, alias="SortBy")


class GetSavingsPlansCoverageRequestDict(TypedDict):
    time_period: DateIntervalDict
    group_by: NotRequired[list[GroupDefinitionAwsCostExplorerServiceOperationsApiDict]]
    granularity: NotRequired[GranularityGetSavingsPlansCoverageRequestOrStr]
    filter: NotRequired[ExpressionDict]
    metrics: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    sort_by: NotRequired[SortDefinitionDict]
