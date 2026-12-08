from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_expression import BcmDashboardsExpression, BcmDashboardsExpressionDict
from .bcm_dashboards_group_definition import BcmDashboardsGroupDefinition, BcmDashboardsGroupDefinitionDict
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .enums.granularity_aws_cost_explorer_service_dashboard_api import (
    GranularityAwsCostExplorerServiceDashboardApiOrStr,
)
from .enums.metric_aws_cost_explorer_service_dashboard_api import MetricAwsCostExplorerServiceDashboardApiOrStr


class CostAndUsageQuery(SdkBaseModel):
    metrics: list[MetricAwsCostExplorerServiceDashboardApiOrStr]
    """The specific cost and usage metrics to retrieve. Valid values for CostAndUsageQuery metrics are AmortizedCost,
    BlendedCost, NetAmortizedCost, NetUnblendedCost, NormalizedUsageAmount, UnblendedCost, and UsageQuantity."""

    time_range: DateTimeRange = Field(alias="timeRange")
    granularity: GranularityAwsCostExplorerServiceDashboardApiOrStr
    """The granularity of the retrieved data: HOURLY, DAILY, or MONTHLY."""

    group_by: Optional[list[BcmDashboardsGroupDefinition]] = Field(default=UNSET, alias="groupBy")
    """Specifies how to group the retrieved data, such as by SERVICE, ACCOUNT, or TAG."""

    filter: Optional[BcmDashboardsExpression] = UNSET


class CostAndUsageQueryDict(TypedDict):
    metrics: list[MetricAwsCostExplorerServiceDashboardApiOrStr]
    time_range: DateTimeRangeDict
    granularity: GranularityAwsCostExplorerServiceDashboardApiOrStr
    group_by: NotRequired[list[BcmDashboardsGroupDefinitionDict]]
    filter: NotRequired[BcmDashboardsExpressionDict]
