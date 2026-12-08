from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_period_range import BillingPeriodRange, BillingPeriodRangeDict
from .enums.group_by import GroupByOrStr


class GetBillingGroupCostReportRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Number (ARN) that uniquely identifies the billing group."""

    billing_period_range: Optional[BillingPeriodRange] = Field(default=UNSET, alias="BillingPeriodRange")
    group_by: Optional[list[GroupByOrStr]] = Field(default=UNSET, alias="GroupBy")
    """A list of strings that specify the attributes that are used to break down costs in the margin summary reports for
    the billing group. For example, you can view your costs by the Amazon Web Services service name or the billing
    period."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of margin summary reports to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token used on subsequent calls to get reports."""


class GetBillingGroupCostReportRequestDict(TypedDict):
    arn: str
    billing_period_range: NotRequired[BillingPeriodRangeDict]
    group_by: NotRequired[list[GroupByOrStr]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
