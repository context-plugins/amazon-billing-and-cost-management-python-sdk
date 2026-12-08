from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BackfillStatus(str, Enum):
    """The status of the cost allocation tag backfill request."""

    SUCCEEDED = "SUCCEEDED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    __str__ = str.__str__


BackfillStatusOrStr: TypeAlias = Annotated[BackfillStatus | str, open_enum_validator(BackfillStatus)]
