from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsCostExplorerServiceRecommendationsApi(str, Enum):
    """The type of EC2 Auto Scaling group, showing whether it consists of a single instance type or mixed instance
    types."""

    SINGLE_INSTANCE_TYPE = "SingleInstanceType"
    MIXED_INSTANCE_TYPES = "MixedInstanceTypes"

    __str__ = str.__str__


TypeAwsCostExplorerServiceRecommendationsApiOrStr: TypeAlias = Annotated[
    TypeAwsCostExplorerServiceRecommendationsApi | str,
    open_enum_validator(TypeAwsCostExplorerServiceRecommendationsApi),
]
