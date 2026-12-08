from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budgeted_and_actual_amounts import BudgetedAndActualAmounts, BudgetedAndActualAmountsDict
from .budgets_expression import BudgetsExpression, BudgetsExpressionDict
from .cost_types import CostTypes, CostTypesDict
from .enums.budget_type_aws_cost_explorer_service_operations_api import (
    BudgetTypeAwsCostExplorerServiceOperationsApiOrStr,
)
from .enums.metric import MetricOrStr
from .enums.time_unit_aws_cost_explorer_service_operations_api import TimeUnitAwsCostExplorerServiceOperationsApiOrStr


class BudgetPerformanceHistory(SdkBaseModel):
    budget_name: Optional[str] = Field(default=UNSET, alias="BudgetName")
    budget_type: Optional[BudgetTypeAwsCostExplorerServiceOperationsApiOrStr] = Field(default=UNSET, alias="BudgetType")
    cost_filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="CostFilters")
    """The history of the cost filters for a budget during the specified time period."""

    cost_types: Optional[CostTypes] = Field(default=UNSET, alias="CostTypes")
    time_unit: Optional[TimeUnitAwsCostExplorerServiceOperationsApiOrStr] = Field(default=UNSET, alias="TimeUnit")
    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    budgeted_and_actual_amounts_list: Optional[list[BudgetedAndActualAmounts]] = Field(
        default=UNSET, alias="BudgetedAndActualAmountsList"
    )
    """A list of amounts of cost or usage that you created budgets for, which are compared to your actual costs or
    usage."""

    filter_expression: Optional[BudgetsExpression] = Field(default=UNSET, alias="FilterExpression")
    metrics: Optional[list[MetricOrStr]] = Field(default=UNSET, alias="Metrics")
    """The definition for how the budget data is aggregated."""


class BudgetPerformanceHistoryDict(TypedDict):
    budget_name: NotRequired[str]
    budget_type: NotRequired[BudgetTypeAwsCostExplorerServiceOperationsApiOrStr]
    cost_filters: NotRequired[dict[str, Any]]
    cost_types: NotRequired[CostTypesDict]
    time_unit: NotRequired[TimeUnitAwsCostExplorerServiceOperationsApiOrStr]
    billing_view_arn: NotRequired[str]
    budgeted_and_actual_amounts_list: NotRequired[list[BudgetedAndActualAmountsDict]]
    filter_expression: NotRequired[BudgetsExpressionDict]
    metrics: NotRequired[list[MetricOrStr]]
