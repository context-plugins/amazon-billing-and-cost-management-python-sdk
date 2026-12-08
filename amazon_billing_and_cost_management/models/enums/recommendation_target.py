from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecommendationTarget(str, Enum):
    """The option to see recommendations within the same instance family or recommendations for instances across other
    families. The default value is SAME_INSTANCE_FAMILY."""

    SAME_INSTANCE_FAMILY = "SAME_INSTANCE_FAMILY"
    CROSS_INSTANCE_FAMILY = "CROSS_INSTANCE_FAMILY"

    __str__ = str.__str__


RecommendationTargetOrStr: TypeAlias = Annotated[RecommendationTarget | str, open_enum_validator(RecommendationTarget)]
