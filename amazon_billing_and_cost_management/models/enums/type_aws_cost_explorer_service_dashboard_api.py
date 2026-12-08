from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCostExplorerServiceDashboardApi(str, Enum):
    """The type of grouping to apply."""

    DIMENSION = "DIMENSION"
    TAG = "TAG"
    COST_CATEGORY = "COST_CATEGORY"

    __str__ = str.__str__


TypeAwsCostExplorerServiceDashboardApiOrStr: TypeAlias = Annotated[
    TypeAwsCostExplorerServiceDashboardApi | str, open_enum_validator(TypeAwsCostExplorerServiceDashboardApi)
]
