from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsCostExplorerServiceBillScenarioApi(str, Enum):
    """The name of the filter attribute."""

    STATUS = "STATUS"
    NAME = "NAME"
    GROUP_SHARING_PREFERENCE = "GROUP_SHARING_PREFERENCE"
    COST_CATEGORY_ARN = "COST_CATEGORY_ARN"

    __str__ = str.__str__


NameAwsCostExplorerServiceBillScenarioApiOrStr: TypeAlias = Annotated[
    NameAwsCostExplorerServiceBillScenarioApi | str, open_enum_validator(NameAwsCostExplorerServiceBillScenarioApi)
]
