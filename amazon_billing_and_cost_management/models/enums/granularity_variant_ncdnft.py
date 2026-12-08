from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GranularityVariantNcdnft(str, Enum):
    """The time granularity of the retrieved data: HOURLY, DAILY, or MONTHLY."""

    HOURLY = "HOURLY"
    DAILY = "DAILY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


GranularityVariantNcdnftOrStr: TypeAlias = Annotated[
    GranularityVariantNcdnft | str, open_enum_validator(GranularityVariantNcdnft)
]
