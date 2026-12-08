from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplicationType(str, Enum):
    """When the credit is applied during bill computation. Valid values: BEFORE_CROSS_SERVICE_DISCOUNTS,
    AFTER_DISCOUNTS."""

    BEFORE_CROSS_SERVICE_DISCOUNTS = "BEFORE_CROSS_SERVICE_DISCOUNTS"
    AFTER_DISCOUNTS = "AFTER_DISCOUNTS"

    __str__ = str.__str__


ApplicationTypeOrStr: TypeAlias = Annotated[ApplicationType | str, open_enum_validator(ApplicationType)]
