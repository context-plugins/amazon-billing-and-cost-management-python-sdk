from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension_values_with_attributes import DimensionValuesWithAttributes, DimensionValuesWithAttributesDict
from .group_definition import GroupDefinition, GroupDefinitionDict
from .result_by_time import ResultByTime, ResultByTimeDict


class GetCostAndUsageWithResourcesResponse(SdkBaseModel):
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token for the next set of retrievable results. Amazon Web Services provides the token when the response from
    a previous call has more results than the maximum page size."""

    group_definitions: Optional[list[GroupDefinition]] = Field(default=UNSET, alias="GroupDefinitions")
    """The groups that are specified by the Filter or GroupBy parameters in the request."""

    results_by_time: Optional[list[ResultByTime]] = Field(default=UNSET, alias="ResultsByTime")
    """The time period that's covered by the results in the response."""

    dimension_value_attributes: Optional[list[DimensionValuesWithAttributes]] = Field(
        default=UNSET, alias="DimensionValueAttributes"
    )
    """The attributes that apply to a specific dimension value. For example, if the value is a linked account, the
    attribute is that account name."""


class GetCostAndUsageWithResourcesResponseDict(TypedDict):
    next_page_token: NotRequired[str]
    group_definitions: NotRequired[list[GroupDefinitionDict]]
    results_by_time: NotRequired[list[ResultByTimeDict]]
    dimension_value_attributes: NotRequired[list[DimensionValuesWithAttributesDict]]
