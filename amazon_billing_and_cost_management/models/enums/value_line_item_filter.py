from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValueLineItemFilter(str, Enum):
    SAVINGS_PLAN_NEGATION = "SAVINGS_PLAN_NEGATION"

    __str__ = str.__str__


ValueLineItemFilterOrStr: TypeAlias = Annotated[ValueLineItemFilter | str, open_enum_validator(ValueLineItemFilter)]
