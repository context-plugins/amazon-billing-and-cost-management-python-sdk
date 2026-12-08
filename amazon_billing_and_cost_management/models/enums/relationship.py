from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Relationship(str, Enum):
    """The type of relationship between the custom line item and the associated resource."""

    PARENT = "PARENT"
    CHILD = "CHILD"

    __str__ = str.__str__


RelationshipOrStr: TypeAlias = Annotated[Relationship | str, open_enum_validator(Relationship)]
