from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_billing_group_cost_reports_filter import (
    ListBillingGroupCostReportsFilter,
    ListBillingGroupCostReportsFilterDict,
)


class ListBillingGroupCostReportsRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The preferred billing period for your report."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of reports to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get reports."""

    filters: Optional[ListBillingGroupCostReportsFilter] = Field(default=UNSET, alias="Filters")


class ListBillingGroupCostReportsRequestDict(TypedDict):
    billing_period: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[ListBillingGroupCostReportsFilterDict]
