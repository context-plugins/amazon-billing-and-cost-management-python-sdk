from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_expression import BcmDashboardsExpression, BcmDashboardsExpressionDict
from .bcm_dashboards_group_definition import BcmDashboardsGroupDefinition, BcmDashboardsGroupDefinitionDict
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .enums.granularity_variant_ncdnft import GranularityVariantNcdnftOrStr


class ReservationUtilizationQuery(SdkBaseModel):
    time_range: DateTimeRange = Field(alias="timeRange")
    group_by: Optional[list[BcmDashboardsGroupDefinition]] = Field(default=UNSET, alias="groupBy")
    """Specifies how to group the Reserved Instance utilization data, such as by service, Region, or instance type."""

    granularity: Optional[GranularityVariantNcdnftOrStr] = UNSET
    """The time granularity of the retrieved data: HOURLY, DAILY, or MONTHLY."""

    filter: Optional[BcmDashboardsExpression] = UNSET


class ReservationUtilizationQueryDict(TypedDict):
    time_range: DateTimeRangeDict
    group_by: NotRequired[list[BcmDashboardsGroupDefinitionDict]]
    granularity: NotRequired[GranularityVariantNcdnftOrStr]
    filter: NotRequired[BcmDashboardsExpressionDict]
