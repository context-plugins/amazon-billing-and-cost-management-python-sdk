from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCostExplorerServiceCostCategoriesApi(str, Enum):
    """You can define the CostCategoryRule rule type as either REGULAR or INHERITED_VALUE. The INHERITED_VALUE rule type
    adds the flexibility to define a rule that dynamically inherits the cost category value. This value is from the
    dimension value that's defined by CostCategoryInheritedValueDimension. For example, suppose that you want to costs
    to be dynamically grouped based on the value of a specific tag key. First, choose an inherited value rule type, and
    then choose the tag dimension and specify the tag key to use."""

    REGULAR = "REGULAR"
    INHERITED_VALUE = "INHERITED_VALUE"

    __str__ = str.__str__


TypeAwsCostExplorerServiceCostCategoriesApiOrStr: TypeAlias = Annotated[
    TypeAwsCostExplorerServiceCostCategoriesApi | str, open_enum_validator(TypeAwsCostExplorerServiceCostCategoriesApi)
]
