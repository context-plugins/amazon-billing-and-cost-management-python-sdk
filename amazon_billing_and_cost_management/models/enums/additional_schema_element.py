from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalSchemaElement(str, Enum):
    RESOURCES = "RESOURCES"
    SPLIT_COST_ALLOCATION_DATA = "SPLIT_COST_ALLOCATION_DATA"
    MANUAL_DISCOUNT_COMPATIBILITY = "MANUAL_DISCOUNT_COMPATIBILITY"

    __str__ = str.__str__


AdditionalSchemaElementOrStr: TypeAlias = Annotated[
    AdditionalSchemaElement | str, open_enum_validator(AdditionalSchemaElement)
]
