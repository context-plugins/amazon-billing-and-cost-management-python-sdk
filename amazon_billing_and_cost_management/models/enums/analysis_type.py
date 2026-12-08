from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnalysisType(str, Enum):
    """The type of analysis."""

    MAX_SAVINGS = "MAX_SAVINGS"
    CUSTOM_COMMITMENT = "CUSTOM_COMMITMENT"
    TARGET_AVERAGE_COVERAGE = "TARGET_AVERAGE_COVERAGE"

    __str__ = str.__str__


AnalysisTypeOrStr: TypeAlias = Annotated[AnalysisType | str, open_enum_validator(AnalysisType)]
