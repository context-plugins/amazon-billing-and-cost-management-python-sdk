from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeCostCategoryDefinition(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_DESCRIBE_COST_CATEGORY_DEFINITION = "AWSInsightsIndexService.DescribeCostCategoryDefinition"

    __str__ = str.__str__


XAmzTargetDescribeCostCategoryDefinitionOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeCostCategoryDefinition | str, open_enum_validator(XAmzTargetDescribeCostCategoryDefinition)
]
