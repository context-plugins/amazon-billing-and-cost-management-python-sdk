from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApproximationDimension(str, Enum):
    """The service to evaluate for the usage records. You can choose resource-level data at daily granularity, or hourly
    granularity with or without resource-level data."""

    SERVICE = "SERVICE"
    RESOURCE = "RESOURCE"

    __str__ = str.__str__


ApproximationDimensionOrStr: TypeAlias = Annotated[
    ApproximationDimension | str, open_enum_validator(ApproximationDimension)
]
