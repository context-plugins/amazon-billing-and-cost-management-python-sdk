from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeLineItemFilter(str, Enum):
    """The attribute of the line item filter. This specifies what attribute that you can filter on."""

    LINE_ITEM_TYPE = "LINE_ITEM_TYPE"
    SERVICE = "SERVICE"

    __str__ = str.__str__


AttributeLineItemFilterOrStr: TypeAlias = Annotated[
    AttributeLineItemFilter | str, open_enum_validator(AttributeLineItemFilter)
]
