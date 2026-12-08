from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCostExplorerServiceCostAndUsageApi(str, Enum):
    """The string that represents the type of group."""

    DIMENSION = "DIMENSION"
    TAG = "TAG"
    COST_CATEGORY = "COST_CATEGORY"
    PRODUCT_ATTRIBUTE = "PRODUCT_ATTRIBUTE"

    __str__ = str.__str__


TypeAwsCostExplorerServiceCostAndUsageApiOrStr: TypeAlias = Annotated[
    TypeAwsCostExplorerServiceCostAndUsageApi | str, open_enum_validator(TypeAwsCostExplorerServiceCostAndUsageApi)
]
