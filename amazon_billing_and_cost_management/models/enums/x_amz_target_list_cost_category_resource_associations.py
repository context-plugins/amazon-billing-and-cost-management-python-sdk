from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListCostCategoryResourceAssociations(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_LIST_COST_CATEGORY_RESOURCE_ASSOCIATIONS = "AWSInsightsIndexService.ListCostCategoryResourceAssociations"

    __str__ = str.__str__


XAmzTargetListCostCategoryResourceAssociationsOrStr: TypeAlias = Annotated[
    XAmzTargetListCostCategoryResourceAssociations | str,
    open_enum_validator(XAmzTargetListCostCategoryResourceAssociations),
]
