from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputationRule(str, Enum):
    """The computation rule that determines how the custom line item charges are computed and reflected in the bill."""

    ITEMIZED = "ITEMIZED"
    CONSOLIDATED = "CONSOLIDATED"

    __str__ = str.__str__


ComputationRuleOrStr: TypeAlias = Annotated[ComputationRule | str, open_enum_validator(ComputationRule)]
