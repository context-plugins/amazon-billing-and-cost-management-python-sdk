from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Component(str, Enum):
    """The Cost Management product name of the applied status."""

    COST_EXPLORER = "COST_EXPLORER"

    __str__ = str.__str__


ComponentOrStr: TypeAlias = Annotated[Component | str, open_enum_validator(Component)]
