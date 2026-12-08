from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalArtifact(str, Enum):
    REDSHIFT = "REDSHIFT"
    QUICKSIGHT = "QUICKSIGHT"
    ATHENA = "ATHENA"

    __str__ = str.__str__


AdditionalArtifactOrStr: TypeAlias = Annotated[AdditionalArtifact | str, open_enum_validator(AdditionalArtifact)]
