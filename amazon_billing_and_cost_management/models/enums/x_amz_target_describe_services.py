from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeServices(str, Enum):
    AWS_PRICE_LIST_SERVICE_DESCRIBE_SERVICES = "AWSPriceListService.DescribeServices"

    __str__ = str.__str__


XAmzTargetDescribeServicesOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeServices | str, open_enum_validator(XAmzTargetDescribeServices)
]
