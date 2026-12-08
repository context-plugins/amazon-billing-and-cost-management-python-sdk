from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.data_type import DataTypeOrStr
from .expression import Expression, ExpressionDict
from .sort_definition import SortDefinition, SortDefinitionDict


class GetSavingsPlansUtilizationDetailsRequest(SdkBaseModel):
    time_period: DateInterval = Field(alias="TimePeriod")
    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    data_type: Optional[list[DataTypeOrStr]] = Field(default=UNSET, alias="DataType")
    """The data type."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of items to be returned in a response. The default is 20, with a minimum value of 1."""

    sort_by: Optional[SortDefinition] = Field(default=UNSET, alias="SortBy")


class GetSavingsPlansUtilizationDetailsRequestDict(TypedDict):
    time_period: DateIntervalDict
    filter: NotRequired[ExpressionDict]
    data_type: NotRequired[list[DataTypeOrStr]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    sort_by: NotRequired[SortDefinitionDict]
