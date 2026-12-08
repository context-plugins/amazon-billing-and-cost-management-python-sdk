from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MatchOptionLineItemFilter(str, Enum):
    """The match criteria of the line item filter. This parameter specifies whether not to include the resource value
    from the billing group total cost."""

    NOT_EQUAL = "NOT_EQUAL"
    EQUAL = "EQUAL"

    __str__ = str.__str__


MatchOptionLineItemFilterOrStr: TypeAlias = Annotated[
    MatchOptionLineItemFilter | str, open_enum_validator(MatchOptionLineItemFilter)
]
