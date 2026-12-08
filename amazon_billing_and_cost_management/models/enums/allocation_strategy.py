from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategy(str, Enum):
    """The strategy used for allocating instances, based on a predefined priority order or based on the lowest available
    price."""

    PRIORITIZED = "Prioritized"
    LOWEST_PRICE = "LowestPrice"

    __str__ = str.__str__


AllocationStrategyOrStr: TypeAlias = Annotated[AllocationStrategy | str, open_enum_validator(AllocationStrategy)]
