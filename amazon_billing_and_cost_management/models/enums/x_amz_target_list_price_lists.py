from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPriceLists(str, Enum):
    AWS_PRICE_LIST_SERVICE_LIST_PRICE_LISTS = "AWSPriceListService.ListPriceLists"

    __str__ = str.__str__


XAmzTargetListPriceListsOrStr: TypeAlias = Annotated[
    XAmzTargetListPriceLists | str, open_enum_validator(XAmzTargetListPriceLists)
]
