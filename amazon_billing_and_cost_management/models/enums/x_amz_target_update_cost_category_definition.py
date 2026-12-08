from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateCostCategoryDefinition(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_UPDATE_COST_CATEGORY_DEFINITION = "AWSInsightsIndexService.UpdateCostCategoryDefinition"

    __str__ = str.__str__


XAmzTargetUpdateCostCategoryDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateCostCategoryDefinition | str, open_enum_validator(XAmzTargetUpdateCostCategoryDefinition)
]
