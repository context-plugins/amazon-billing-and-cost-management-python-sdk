from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GenerationStatus(str, Enum):
    """Indicates whether the recommendation generation succeeded, is processing, or failed."""

    SUCCEEDED = "SUCCEEDED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    __str__ = str.__str__


GenerationStatusOrStr: TypeAlias = Annotated[GenerationStatus | str, open_enum_validator(GenerationStatus)]
