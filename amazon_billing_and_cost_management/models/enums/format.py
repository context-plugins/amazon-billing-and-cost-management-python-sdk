from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Format(str, Enum):
    """The file format for the data export."""

    TEXT_OR_CSV = "TEXT_OR_CSV"
    PARQUET = "PARQUET"

    __str__ = str.__str__


FormatOrStr: TypeAlias = Annotated[Format | str, open_enum_validator(Format)]
