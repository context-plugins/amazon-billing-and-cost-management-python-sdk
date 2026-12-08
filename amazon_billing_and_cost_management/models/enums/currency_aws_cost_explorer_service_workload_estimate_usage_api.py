from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApi(str, Enum):
    """The currency of the estimated cost."""

    USD = "USD"

    __str__ = str.__str__


CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr: TypeAlias = Annotated[
    CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApi | str,
    open_enum_validator(CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApi),
]
