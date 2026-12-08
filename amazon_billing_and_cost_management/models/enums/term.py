from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Term(str, Enum):
    """The preferred length of the commitment period. If the value is null, it will default to ThreeYears (highest
    savings) where applicable."""

    ONE_YEAR = "OneYear"
    THREE_YEARS = "ThreeYears"

    __str__ = str.__str__


TermOrStr: TypeAlias = Annotated[Term | str, open_enum_validator(Term)]
