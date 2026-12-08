from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .budgets_cost_category_values import BudgetsCostCategoryValues, BudgetsCostCategoryValuesDict
from .budgets_product_attribute_values import BudgetsProductAttributeValues, BudgetsProductAttributeValuesDict
from .budgets_tag_values import BudgetsTagValues, BudgetsTagValuesDict
from .expression_dimension_values import ExpressionDimensionValues, ExpressionDimensionValuesDict


class BudgetsExpression(SdkBaseModel):
    or_: Optional[list[BudgetsExpression]] = Field(default=UNSET, alias="Or")
    """Return results that match either Dimension object."""

    and_: Optional[list[BudgetsExpression]] = Field(default=UNSET, alias="And")
    """Return results that match both Dimension objects."""

    not_: Optional[BudgetsExpression] = Field(default=UNSET, alias="Not")
    dimensions: Optional[ExpressionDimensionValues] = Field(default=UNSET, alias="Dimensions")
    tags: Optional[BudgetsTagValues] = Field(default=UNSET, alias="Tags")
    cost_categories: Optional[BudgetsCostCategoryValues] = Field(default=UNSET, alias="CostCategories")
    product_attributes: Optional[BudgetsProductAttributeValues] = Field(default=UNSET, alias="ProductAttributes")


class BudgetsExpressionDict(TypedDict):
    or_: NotRequired[list[BudgetsExpressionDict]]
    and_: NotRequired[list[BudgetsExpressionDict]]
    not_: NotRequired[BudgetsExpressionDict]
    dimensions: NotRequired[ExpressionDimensionValuesDict]
    tags: NotRequired[BudgetsTagValuesDict]
    cost_categories: NotRequired[BudgetsCostCategoryValuesDict]
    product_attributes: NotRequired[BudgetsProductAttributeValuesDict]
