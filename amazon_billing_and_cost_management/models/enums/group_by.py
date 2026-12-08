from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupBy(str, Enum):
    PRODUCT_NAME = "PRODUCT_NAME"
    BILLING_PERIOD = "BILLING_PERIOD"

    __str__ = str.__str__


GroupByOrStr: TypeAlias = Annotated[GroupBy | str, open_enum_validator(GroupBy)]
