from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputationRuleCustomLineItemVersionListElement(str, Enum):
    """The computation rule for a specific version of a custom line item, determining how charges are computed and
    reflected in the bill."""

    ITEMIZED = "ITEMIZED"
    CONSOLIDATED = "CONSOLIDATED"

    __str__ = str.__str__


ComputationRuleCustomLineItemVersionListElementOrStr: TypeAlias = Annotated[
    ComputationRuleCustomLineItemVersionListElement | str,
    open_enum_validator(ComputationRuleCustomLineItemVersionListElement),
]
