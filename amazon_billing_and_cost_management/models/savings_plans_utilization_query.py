from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_expression import BcmDashboardsExpression, BcmDashboardsExpressionDict
from .date_time_range import DateTimeRange, DateTimeRangeDict
from .enums.granularity_variant_ncdnft import GranularityVariantNcdnftOrStr


class SavingsPlansUtilizationQuery(SdkBaseModel):
    time_range: DateTimeRange = Field(alias="timeRange")
    granularity: Optional[GranularityVariantNcdnftOrStr] = UNSET
    """The time granularity of the retrieved data: HOURLY, DAILY, or MONTHLY."""

    filter: Optional[BcmDashboardsExpression] = UNSET


class SavingsPlansUtilizationQueryDict(TypedDict):
    time_range: DateTimeRangeDict
    granularity: NotRequired[GranularityVariantNcdnftOrStr]
    filter: NotRequired[BcmDashboardsExpressionDict]
