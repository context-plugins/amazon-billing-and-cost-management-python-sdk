from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetDimensionValues(str, Enum):
    AWS_INSIGHTS_INDEX_SERVICE_GET_DIMENSION_VALUES = "AWSInsightsIndexService.GetDimensionValues"

    __str__ = str.__str__


XAmzTargetGetDimensionValuesOrStr: TypeAlias = Annotated[
    XAmzTargetGetDimensionValues | str, open_enum_validator(XAmzTargetGetDimensionValues)
]
