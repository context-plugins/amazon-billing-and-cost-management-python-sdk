from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_expression import BcmDashboardsExpression, BcmDashboardsExpressionDict
from .bcm_dashboards_group_definition import BcmDashboardsGroupDefinition, BcmDashboardsGroupDefinitionDict
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .enums.granularity_variant_ncdnft import GranularityVariantNcdnftOrStr
from .enums.metric_aws_cost_explorer_service_dashboard_api import MetricAwsCostExplorerServiceDashboardApiOrStr


class ReservationCoverageQuery(SdkBaseModel):
    time_range: DateTimeRange = Field(alias="timeRange")
    group_by: Optional[list[BcmDashboardsGroupDefinition]] = Field(default=UNSET, alias="groupBy")
    """Specifies how to group the Reserved Instance coverage data, such as by service, Region, or instance type."""

    granularity: Optional[GranularityVariantNcdnftOrStr] = UNSET
    """The time granularity of the retrieved data: HOURLY, DAILY, or MONTHLY."""

    filter: Optional[BcmDashboardsExpression] = UNSET
    metrics: Optional[list[MetricAwsCostExplorerServiceDashboardApiOrStr]] = UNSET
    """The coverage metrics to include in the results. Valid values for ReservationCoverageQuery metrics are Hour, Unit,
    and Cost."""


class ReservationCoverageQueryDict(TypedDict):
    time_range: DateTimeRangeDict
    group_by: NotRequired[list[BcmDashboardsGroupDefinitionDict]]
    granularity: NotRequired[GranularityVariantNcdnftOrStr]
    filter: NotRequired[BcmDashboardsExpressionDict]
    metrics: NotRequired[list[MetricAwsCostExplorerServiceDashboardApiOrStr]]
