from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_cost_explorer_service_budgets_api import StatusAwsCostExplorerServiceBudgetsApiOrStr
from .enums.status_reason_aws_cost_explorer_service_budgets_api import StatusReasonAwsCostExplorerServiceBudgetsApiOrStr


class HealthStatus(SdkBaseModel):
    status: Optional[StatusAwsCostExplorerServiceBudgetsApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the billing view resource."""

    status_reason: Optional[StatusReasonAwsCostExplorerServiceBudgetsApiOrStr] = Field(
        default=UNSET, alias="StatusReason"
    )
    """The reason for the current status. BILLING_VIEW_NO_ACCESS: The billing view resource does not grant
    billing:GetBillingViewData permission to this account. BILLING_VIEW_UNHEALTHY: The billing view associated with the
    budget is unhealthy. FILTER_INVALID: The filter contains reference to an account you do not have access to.
    MULTI_YEAR_HISTORICAL_DATA_DISABLED: The budget is not being updated. Enable multi-year historical data in your Cost
    Management preferences."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")


class HealthStatusDict(TypedDict):
    status: NotRequired[StatusAwsCostExplorerServiceBudgetsApiOrStr]
    status_reason: NotRequired[StatusReasonAwsCostExplorerServiceBudgetsApiOrStr]
    last_updated_time: NotRequired[RFC3339DateTime]
