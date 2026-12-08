from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.granularity_get_reservation_coverage_request import GranularityGetReservationCoverageRequestOrStr
from .expression import Expression, ExpressionDict
from .group_definition_aws_cost_explorer_service_operations_api import (
    GroupDefinitionAwsCostExplorerServiceOperationsApi,
    GroupDefinitionAwsCostExplorerServiceOperationsApiDict,
)
from .sort_definition import SortDefinition, SortDefinitionDict


class GetReservationCoverageRequest(SdkBaseModel):
    time_period: DateInterval = Field(alias="TimePeriod")
    group_by: Optional[list[GroupDefinitionAwsCostExplorerServiceOperationsApi]] = Field(default=UNSET, alias="GroupBy")
    """You can group the data by the following attributes: AZ CACHE_ENGINE DATABASE_ENGINE DEPLOYMENT_OPTION
    INSTANCE_TYPE INVOICING_ENTITY LINKED_ACCOUNT OPERATING_SYSTEM PLATFORM REGION TENANCY"""

    granularity: Optional[GranularityGetReservationCoverageRequestOrStr] = Field(default=UNSET, alias="Granularity")
    """The granularity of the Amazon Web Services cost data for the reservation. Valid values are MONTHLY and DAILY. If
    GroupBy is set, Granularity can't be set. If Granularity isn't set, the response object doesn't include Granularity,
    either MONTHLY or DAILY. The GetReservationCoverage operation supports only DAILY and MONTHLY granularities."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    metrics: Optional[list[str]] = Field(default=UNSET, alias="Metrics")
    """The measurement that you want your reservation coverage reported in. Valid values are Hour, Unit, and Cost. You
    can use multiple values in a request."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    sort_by: Optional[SortDefinition] = Field(default=UNSET, alias="SortBy")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that you returned for this request. If more objects are available, in the response,
    Amazon Web Services provides a NextPageToken value that you can use in a subsequent call to get the next batch of
    objects."""


class GetReservationCoverageRequestDict(TypedDict):
    time_period: DateIntervalDict
    group_by: NotRequired[list[GroupDefinitionAwsCostExplorerServiceOperationsApiDict]]
    granularity: NotRequired[GranularityGetReservationCoverageRequestOrStr]
    filter: NotRequired[ExpressionDict]
    metrics: NotRequired[list[str]]
    next_page_token: NotRequired[str]
    sort_by: NotRequired[SortDefinitionDict]
    max_results: NotRequired[int]
