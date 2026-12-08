from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetProducts(str, Enum):
    AWS_PRICE_LIST_SERVICE_GET_PRODUCTS = "AWSPriceListService.GetProducts"

    __str__ = str.__str__


XAmzTargetGetProductsOrStr: TypeAlias = Annotated[
    XAmzTargetGetProducts | str, open_enum_validator(XAmzTargetGetProducts)
]
