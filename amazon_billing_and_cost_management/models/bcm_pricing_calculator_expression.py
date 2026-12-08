from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .expression_filter import ExpressionFilter, ExpressionFilterDict


class BcmPricingCalculatorExpression(SdkBaseModel):
    and_: Optional[list[BcmPricingCalculatorExpression]] = Field(default=UNSET, alias="and")
    """A list of expressions to be combined with AND logic."""

    or_: Optional[list[BcmPricingCalculatorExpression]] = Field(default=UNSET, alias="or")
    """A list of expressions to be combined with OR logic."""

    not_: Optional[BcmPricingCalculatorExpression] = Field(default=UNSET, alias="not")
    cost_categories: Optional[ExpressionFilter] = Field(default=UNSET, alias="costCategories")
    dimensions: Optional[ExpressionFilter] = UNSET
    tags: Optional[ExpressionFilter] = UNSET


class BcmPricingCalculatorExpressionDict(TypedDict):
    and_: NotRequired[list[BcmPricingCalculatorExpressionDict]]
    or_: NotRequired[list[BcmPricingCalculatorExpressionDict]]
    not_: NotRequired[BcmPricingCalculatorExpressionDict]
    cost_categories: NotRequired[ExpressionFilterDict]
    dimensions: NotRequired[ExpressionFilterDict]
    tags: NotRequired[ExpressionFilterDict]
