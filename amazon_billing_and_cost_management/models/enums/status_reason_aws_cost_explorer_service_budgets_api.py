from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusReasonAwsCostExplorerServiceBudgetsApi(str, Enum):
    """The reason for the current status. BILLING_VIEW_NO_ACCESS: The billing view resource does not grant
    billing:GetBillingViewData permission to this account. BILLING_VIEW_UNHEALTHY: The billing view associated with the
    budget is unhealthy. FILTER_INVALID: The filter contains reference to an account you do not have access to.
    MULTI_YEAR_HISTORICAL_DATA_DISABLED: The budget is not being updated. Enable multi-year historical data in your Cost
    Management preferences."""

    BILLING_VIEW_NO_ACCESS = "BILLING_VIEW_NO_ACCESS"
    BILLING_VIEW_UNHEALTHY = "BILLING_VIEW_UNHEALTHY"
    FILTER_INVALID = "FILTER_INVALID"
    MULTI_YEAR_HISTORICAL_DATA_DISABLED = "MULTI_YEAR_HISTORICAL_DATA_DISABLED"

    __str__ = str.__str__


StatusReasonAwsCostExplorerServiceBudgetsApiOrStr: TypeAlias = Annotated[
    StatusReasonAwsCostExplorerServiceBudgetsApi | str,
    open_enum_validator(StatusReasonAwsCostExplorerServiceBudgetsApi),
]
