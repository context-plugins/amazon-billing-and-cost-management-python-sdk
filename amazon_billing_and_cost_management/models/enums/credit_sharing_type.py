from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CreditSharingType(str, Enum):
    """The sharing configuration for the credit. Valid values: DEFAULT, DISABLED, CUSTOM, COST_CATEGORY_RULE."""

    DEFAULT = "DEFAULT"
    DISABLED = "DISABLED"
    CUSTOM = "CUSTOM"
    COST_CATEGORY_RULE = "COST_CATEGORY_RULE"

    __str__ = str.__str__


CreditSharingTypeOrStr: TypeAlias = Annotated[CreditSharingType | str, open_enum_validator(CreditSharingType)]
