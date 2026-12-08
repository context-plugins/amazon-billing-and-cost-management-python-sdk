from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Compression(str, Enum):
    """The compression type for the data export."""

    GZIP = "GZIP"
    PARQUET = "PARQUET"
    ZIP = "ZIP"

    __str__ = str.__str__


CompressionOrStr: TypeAlias = Annotated[Compression | str, open_enum_validator(Compression)]
