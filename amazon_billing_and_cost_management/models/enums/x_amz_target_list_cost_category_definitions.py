from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCostCategoryDefinitions(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_DEFINITIONS = "AWSInsightsIndexService.ListCostCategoryDefinitions"

    __str__ = str.__str__


XAmzTargetListCostCategoryDefinitionsOrStr: TypeAlias = Annotated[
    XAmzTargetListCostCategoryDefinitions | str, open_enum_validator(XAmzTargetListCostCategoryDefinitions)
]
