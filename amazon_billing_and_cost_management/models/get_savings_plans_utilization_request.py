from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .date_interval import DateInterval, DateIntervalDict
from .enums.granularity_get_savings_plans_utilization_request import GranularityGetSavingsPlansUtilizationRequestOrStr
from .expression import Expression, ExpressionDict
from .sort_definition import SortDefinition, SortDefinitionDict


class GetSavingsPlansUtilizationRequest(SdkBaseModel):
    time_period: DateInterval = Field(alias="TimePeriod")
    granularity: Optional[GranularityGetSavingsPlansUtilizationRequestOrStr] = Field(default=UNSET, alias="Granularity")
    """The granularity of the Amazon Web Services utillization data for your Savings Plans. The
    GetSavingsPlansUtilization operation supports only DAILY and MONTHLY granularities."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    sort_by: Optional[SortDefinition] = Field(default=UNSET, alias="SortBy")


class GetSavingsPlansUtilizationRequestDict(TypedDict):
    time_period: DateIntervalDict
    granularity: NotRequired[GranularityGetSavingsPlansUtilizationRequestOrStr]
    filter: NotRequired[ExpressionDict]
    sort_by: NotRequired[SortDefinitionDict]
