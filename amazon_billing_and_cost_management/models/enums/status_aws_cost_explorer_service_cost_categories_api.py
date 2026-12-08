from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsCostExplorerServiceCostCategoriesApi(str, Enum):
    """The process status for a specific cost category."""

    PROCESSING = "PROCESSING"
    APPLIED = "APPLIED"

    __str__ = str.__str__


StatusAwsCostExplorerServiceCostCategoriesApiOrStr: TypeAlias = Annotated[
    StatusAwsCostExplorerServiceCostCategoriesApi | str,
    open_enum_validator(StatusAwsCostExplorerServiceCostCategoriesApi),
]
