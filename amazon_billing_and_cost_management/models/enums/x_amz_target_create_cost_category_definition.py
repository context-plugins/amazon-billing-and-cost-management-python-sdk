from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCostCategoryDefinition(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_CREATE_COST_CATEGORY_DEFINITION = "AWSInsightsIndexService.CreateCostCategoryDefinition"

    __str__ = str.__str__


XAmzTargetCreateCostCategoryDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCostCategoryDefinition | str, open_enum_validator(XAmzTargetCreateCostCategoryDefinition)
]
