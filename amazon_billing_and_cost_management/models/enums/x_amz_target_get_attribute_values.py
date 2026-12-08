from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetAttributeValues(str, Enum):
    AWS_PRICE_LIST_SERVICE_GET_ATTRIBUTE_VALUES = "AWSPriceListService.GetAttributeValues"

    __str__ = str.__str__


XAmzTargetGetAttributeValuesOrStr: TypeAlias = Annotated[
    XAmzTargetGetAttributeValues | str, open_enum_validator(XAmzTargetGetAttributeValues)
]
