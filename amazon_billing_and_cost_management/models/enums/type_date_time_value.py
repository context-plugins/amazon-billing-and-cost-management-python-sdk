from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeDateTimeValue(str, Enum):
    """The type of date/time value: ABSOLUTE for specific dates or RELATIVE for dynamic time periods."""

    ABSOLUTE = "ABSOLUTE"
    RELATIVE = "RELATIVE"

    __str__ = str.__str__


TypeDateTimeValueOrStr: TypeAlias = Annotated[TypeDateTimeValue | str, open_enum_validator(TypeDateTimeValue)]
