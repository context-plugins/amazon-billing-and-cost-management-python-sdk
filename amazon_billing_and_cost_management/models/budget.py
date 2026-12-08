from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .auto_adjust_data import AutoAdjustData, AutoAdjustDataDict
from .budgets_expression import BudgetsExpression, BudgetsExpressionDict
from .calculated_spend import CalculatedSpend, CalculatedSpendDict
from .cost_types import CostTypes, CostTypesDict
from .enums.budget_type import BudgetTypeOrStr
from .enums.metric import MetricOrStr
from .enums.time_unit import TimeUnitOrStr
from .health_status import HealthStatus, HealthStatusDict
from .spend import Spend, SpendDict
from .time_period import TimePeriod, TimePeriodDict


class Budget(SdkBaseModel):
    budget_name: str = Field(alias="BudgetName")
    r"""The name of a budget. The name must be unique within an account. The : and \ characters, and the "/action/"
    substring, aren't allowed in BudgetName. Budget names are validated for content. Names that contain phone numbers,
    URLs, or email addresses combined with certain terms may be rejected."""

    budget_limit: Optional[Spend] = Field(default=UNSET, alias="BudgetLimit")
    planned_budget_limits: Optional[dict[str, Spend]] = Field(default=UNSET, alias="PlannedBudgetLimits")
    """A map containing multiple BudgetLimit, including current or future limits. PlannedBudgetLimits is available for
    cost or usage budget and supports both monthly and quarterly TimeUnit. For monthly budgets, provide 12 months of
    PlannedBudgetLimits values. This must start from the current month and include the next 11 months. The key is the
    start of the month, UTC in epoch seconds. For quarterly budgets, provide four quarters of PlannedBudgetLimits value
    entries in standard calendar quarter increments. This must start from the current quarter and include the next three
    quarters. The key is the sta"""

    cost_filters: Optional[dict[str, Any]] = Field(default=UNSET, alias="CostFilters")
    """The cost filters, such as Region, Service, LinkedAccount, Tag, or CostCategory, that are applied to a budget.
    Amazon Web Services Budgets supports the following services as a Service filter for RI budgets: Amazon EC2 Amazon
    Redshift Amazon Relational Database Service Amazon ElastiCache Amazon OpenSearch Service"""

    cost_types: Optional[CostTypes] = Field(default=UNSET, alias="CostTypes")
    time_unit: TimeUnitOrStr = Field(alias="TimeUnit")
    """The length of time until a budget resets the actual and forecasted spend."""

    time_period: Optional[TimePeriod] = Field(default=UNSET, alias="TimePeriod")
    calculated_spend: Optional[CalculatedSpend] = Field(default=UNSET, alias="CalculatedSpend")
    budget_type: BudgetTypeOrStr = Field(alias="BudgetType")
    """Specifies whether this budget tracks costs, usage, RI utilization, RI coverage, Savings Plans utilization, or
    Savings Plans coverage."""

    last_updated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdatedTime")
    """The last time that you updated this budget."""

    auto_adjust_data: Optional[AutoAdjustData] = Field(default=UNSET, alias="AutoAdjustData")
    filter_expression: Optional[BudgetsExpression] = Field(default=UNSET, alias="FilterExpression")
    metrics: Optional[list[MetricOrStr]] = Field(default=UNSET, alias="Metrics")
    """The definition for how the budget data is aggregated."""

    billing_view_arn: Optional[str] = Field(default=UNSET, alias="BillingViewArn")
    """The Amazon Resource Name (ARN) that uniquely identifies a specific billing view. The ARN is used to specify which
    particular billing view you want to interact with or retrieve information from when making API calls related to
    Amazon Web Services Billing and Cost Management features. The BillingViewArn can be retrieved by calling the
    ListBillingViews API."""

    health_status: Optional[HealthStatus] = Field(default=UNSET, alias="HealthStatus")


class BudgetDict(TypedDict):
    budget_name: str
    budget_limit: NotRequired[SpendDict]
    planned_budget_limits: NotRequired[dict[str, SpendDict]]
    cost_filters: NotRequired[dict[str, Any]]
    cost_types: NotRequired[CostTypesDict]
    time_unit: TimeUnitOrStr
    time_period: NotRequired[TimePeriodDict]
    calculated_spend: NotRequired[CalculatedSpendDict]
    budget_type: BudgetTypeOrStr
    last_updated_time: NotRequired[RFC3339DateTime]
    auto_adjust_data: NotRequired[AutoAdjustDataDict]
    filter_expression: NotRequired[BudgetsExpressionDict]
    metrics: NotRequired[list[MetricOrStr]]
    billing_view_arn: NotRequired[str]
    health_status: NotRequired[HealthStatusDict]
