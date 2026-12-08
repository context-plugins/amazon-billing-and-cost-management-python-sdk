from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_inherited_value_dimension import (
    CostCategoryInheritedValueDimension,
    CostCategoryInheritedValueDimensionDict,
)
from .enums.type_aws_cost_explorer_service_cost_categories_api import TypeAwsCostExplorerServiceCostCategoriesApiOrStr
from .expression import Expression, ExpressionDict


class CostCategoryRule(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    rule: Optional[Expression] = Field(default=UNSET, alias="Rule")
    inherited_value: Optional[CostCategoryInheritedValueDimension] = Field(default=UNSET, alias="InheritedValue")
    type_: Optional[TypeAwsCostExplorerServiceCostCategoriesApiOrStr] = Field(default=UNSET, alias="Type")
    """You can define the CostCategoryRule rule type as either REGULAR or INHERITED_VALUE. The INHERITED_VALUE rule type
    adds the flexibility to define a rule that dynamically inherits the cost category value. This value is from the
    dimension value that's defined by CostCategoryInheritedValueDimension. For example, suppose that you want to costs
    to be dynamically grouped based on the value of a specific tag key. First, choose an inherited value rule type, and
    then choose the tag dimension and specify the tag key to use."""


class CostCategoryRuleDict(TypedDict):
    value: NotRequired[str]
    rule: NotRequired[ExpressionDict]
    inherited_value: NotRequired[CostCategoryInheritedValueDimensionDict]
    type_: NotRequired[TypeAwsCostExplorerServiceCostCategoriesApiOrStr]
