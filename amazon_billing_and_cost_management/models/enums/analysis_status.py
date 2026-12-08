from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisStatus(str, Enum):
    """The status of the analysis."""

    SUCCEEDED = "SUCCEEDED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    __str__ = str.__str__


AnalysisStatusOrStr: TypeAlias = Annotated[AnalysisStatus | str, open_enum_validator(AnalysisStatus)]
