from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TermInYears(str, Enum):
    """The term that you want the Savings Plans commitment for."""

    ONE_YEAR = "ONE_YEAR"
    THREE_YEARS = "THREE_YEARS"

    __str__ = str.__str__


TermInYearsOrStr: TypeAlias = Annotated[TermInYears | str, open_enum_validator(TermInYears)]
