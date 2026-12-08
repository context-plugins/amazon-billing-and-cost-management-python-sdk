from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.granularity_get_reservation_utilization_request import GranularityGetReservationUtilizationRequestOrStr
from .expression import Expression, ExpressionDict
from .group_definition_aws_cost_explorer_service_operations_api import (
    GroupDefinitionAwsCostExplorerServiceOperationsApi,
    GroupDefinitionAwsCostExplorerServiceOperationsApiDict,
)
from .sort_definition import SortDefinition, SortDefinitionDict


class GetReservationUtilizationRequest(SdkBaseModel):
    time_period: DateInterval = Field(alias="TimePeriod")
    group_by: Optional[list[GroupDefinitionAwsCostExplorerServiceOperationsApi]] = Field(default=UNSET, alias="GroupBy")
    """Groups only by SUBSCRIPTION_ID. Metadata is included."""

    granularity: Optional[GranularityGetReservationUtilizationRequestOrStr] = Field(default=UNSET, alias="Granularity")
    """If GroupBy is set, Granularity can't be set. If Granularity isn't set, the response object doesn't include
    Granularity, either MONTHLY or DAILY. If both GroupBy and Granularity aren't set, GetReservationUtilization defaults
    to DAILY. The GetReservationUtilization operation supports only DAILY and MONTHLY granularities."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    sort_by: Optional[SortDefinition] = Field(default=UNSET, alias="SortBy")
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that you returned for this request. If more objects are available, in the response,
    Amazon Web Services provides a NextPageToken value that you can use in a subsequent call to get the next batch of
    objects."""


class GetReservationUtilizationRequestDict(TypedDict):
    time_period: DateIntervalDict
    group_by: NotRequired[list[GroupDefinitionAwsCostExplorerServiceOperationsApiDict]]
    granularity: NotRequired[GranularityGetReservationUtilizationRequestOrStr]
    filter: NotRequired[ExpressionDict]
    sort_by: NotRequired[SortDefinitionDict]
    next_page_token: NotRequired[str]
    max_results: NotRequired[int]
