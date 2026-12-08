from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPriceListFileUrl(str, Enum):
    AWS_PRICE_LIST_SERVICE_GET_PRICE_LIST_FILE_URL = "AWSPriceListService.GetPriceListFileUrl"

    __str__ = str.__str__


XAmzTargetGetPriceListFileUrlOrStr: TypeAlias = Annotated[
    XAmzTargetGetPriceListFileUrl | str, open_enum_validator(XAmzTargetGetPriceListFileUrl)
]
