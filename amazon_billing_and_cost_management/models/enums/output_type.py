from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputType(str, Enum):
    """The output type for the data export."""

    CUSTOM = "CUSTOM"
    ATHENA = "ATHENA"
    REDSHIFT = "REDSHIFT"

    __str__ = str.__str__


OutputTypeOrStr: TypeAlias = Annotated[OutputType | str, open_enum_validator(OutputType)]
