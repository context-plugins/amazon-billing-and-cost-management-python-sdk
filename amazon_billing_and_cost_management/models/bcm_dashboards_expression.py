from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_dashboards_cost_category_values import BcmDashboardsCostCategoryValues, BcmDashboardsCostCategoryValuesDict
from .bcm_dashboards_dimension_values import BcmDashboardsDimensionValues, BcmDashboardsDimensionValuesDict
from .bcm_dashboards_tag_values import BcmDashboardsTagValues, BcmDashboardsTagValuesDict


class BcmDashboardsExpression(SdkBaseModel):
    or_: Optional[list[BcmDashboardsExpression]] = Field(default=UNSET, alias="or")
    """A list of expressions to combine with OR logic."""

    and_: Optional[list[BcmDashboardsExpression]] = Field(default=UNSET, alias="and")
    """A list of expressions to combine with AND logic."""

    not_: Optional[BcmDashboardsExpression] = Field(default=UNSET, alias="not")
    dimensions: Optional[BcmDashboardsDimensionValues] = UNSET
    tags: Optional[BcmDashboardsTagValues] = UNSET
    cost_categories: Optional[BcmDashboardsCostCategoryValues] = Field(default=UNSET, alias="costCategories")


class BcmDashboardsExpressionDict(TypedDict):
    or_: NotRequired[list[BcmDashboardsExpressionDict]]
    and_: NotRequired[list[BcmDashboardsExpressionDict]]
    not_: NotRequired[BcmDashboardsExpressionDict]
    dimensions: NotRequired[BcmDashboardsDimensionValuesDict]
    tags: NotRequired[BcmDashboardsTagValuesDict]
    cost_categories: NotRequired[BcmDashboardsCostCategoryValuesDict]
