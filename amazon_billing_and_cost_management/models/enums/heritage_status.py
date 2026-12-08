from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HeritageStatus(str, Enum):
    """The tax inheritance status."""

    OPT_IN = "OptIn"
    OPT_OUT = "OptOut"

    __str__ = str.__str__


HeritageStatusOrStr: TypeAlias = Annotated[HeritageStatus | str, open_enum_validator(HeritageStatus)]
