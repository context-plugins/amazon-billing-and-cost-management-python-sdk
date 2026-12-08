from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_group_cost_report_result_element import (
    BillingGroupCostReportResultElement,
    BillingGroupCostReportResultElementDict,
)


class GetBillingGroupCostReportOutput(SdkBaseModel):
    billing_group_cost_report_results: Optional[list[BillingGroupCostReportResultElement]] = Field(
        default=UNSET, alias="BillingGroupCostReportResults"
    )
    """The list of margin summary reports."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token used on subsequent calls to get reports."""


class GetBillingGroupCostReportOutputDict(TypedDict):
    billing_group_cost_report_results: NotRequired[list[BillingGroupCostReportResultElementDict]]
    next_token: NotRequired[str]
