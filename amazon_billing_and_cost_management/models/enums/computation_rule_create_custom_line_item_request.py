from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComputationRuleCreateCustomLineItemRequest(str, Enum):
    """Specifies how the custom line item charges are computed."""

    ITEMIZED = "ITEMIZED"
    CONSOLIDATED = "CONSOLIDATED"

    __str__ = str.__str__


ComputationRuleCreateCustomLineItemRequestOrStr: TypeAlias = Annotated[
    ComputationRuleCreateCustomLineItemRequest | str, open_enum_validator(ComputationRuleCreateCustomLineItemRequest)
]
