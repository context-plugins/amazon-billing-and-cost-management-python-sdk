from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameListBillEstimateLineItemsFilter(str, Enum):
    """The name of the filter attribute."""

    USAGE_ACCOUNT_ID = "USAGE_ACCOUNT_ID"
    SERVICE_CODE = "SERVICE_CODE"
    USAGE_TYPE = "USAGE_TYPE"
    OPERATION = "OPERATION"
    LOCATION = "LOCATION"
    LINE_ITEM_TYPE = "LINE_ITEM_TYPE"

    __str__ = str.__str__


NameListBillEstimateLineItemsFilterOrStr: TypeAlias = Annotated[
    NameListBillEstimateLineItemsFilter | str, open_enum_validator(NameListBillEstimateLineItemsFilter)
]
