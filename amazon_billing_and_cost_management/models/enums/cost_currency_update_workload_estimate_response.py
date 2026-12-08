from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CostCurrencyUpdateWorkloadEstimateResponse(str, Enum):
    """The currency of the updated estimated cost."""

    USD = "USD"

    __str__ = str.__str__


CostCurrencyUpdateWorkloadEstimateResponseOrStr: TypeAlias = Annotated[
    CostCurrencyUpdateWorkloadEstimateResponse | str, open_enum_validator(CostCurrencyUpdateWorkloadEstimateResponse)
]
