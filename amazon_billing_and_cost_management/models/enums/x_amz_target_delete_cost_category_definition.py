from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCostCategoryDefinition(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_DELETE_COST_CATEGORY_DEFINITION = "AWSInsightsIndexService.DeleteCostCategoryDefinition"

    __str__ = str.__str__


XAmzTargetDeleteCostCategoryDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCostCategoryDefinition | str, open_enum_validator(XAmzTargetDeleteCostCategoryDefinition)
]
