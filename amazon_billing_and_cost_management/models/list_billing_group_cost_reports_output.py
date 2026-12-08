from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_group_cost_report_element import BillingGroupCostReportElement, BillingGroupCostReportElementDict


class ListBillingGroupCostReportsOutput(SdkBaseModel):
    billing_group_cost_reports: Optional[list[BillingGroupCostReportElement]] = Field(
        default=UNSET, alias="BillingGroupCostReports"
    )
    """A list of BillingGroupCostReportElement retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get reports."""


class ListBillingGroupCostReportsOutputDict(TypedDict):
    billing_group_cost_reports: NotRequired[list[BillingGroupCostReportElementDict]]
    next_token: NotRequired[str]
