from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_cost_category_values import BillingCostCategoryValues, BillingCostCategoryValuesDict
from .billing_dimension_values import BillingDimensionValues, BillingDimensionValuesDict
from .billing_tag_values import BillingTagValues, BillingTagValuesDict
from .time_range import TimeRange, TimeRangeDict


class BillingExpression(SdkBaseModel):
    dimensions: Optional[BillingDimensionValues] = UNSET
    tags: Optional[BillingTagValues] = UNSET
    cost_categories: Optional[BillingCostCategoryValues] = Field(default=UNSET, alias="costCategories")
    time_range: Optional[TimeRange] = Field(default=UNSET, alias="timeRange")


class BillingExpressionDict(TypedDict):
    dimensions: NotRequired[BillingDimensionValuesDict]
    tags: NotRequired[BillingTagValuesDict]
    cost_categories: NotRequired[BillingCostCategoryValuesDict]
    time_range: NotRequired[TimeRangeDict]
