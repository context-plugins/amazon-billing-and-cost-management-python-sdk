from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceCostCategoriesApi(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_COST_CATEGORIES = "AWSInsightsIndexService.GetCostCategories"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceCostCategoriesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceCostCategoriesApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceCostCategoriesApi),
]
