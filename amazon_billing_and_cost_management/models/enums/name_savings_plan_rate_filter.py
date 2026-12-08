from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSavingsPlanRateFilter(str, Enum):
    """The filter name."""

    REGION = "region"
    INSTANCE_TYPE = "instanceType"
    PRODUCT_DESCRIPTION = "productDescription"
    TENANCY = "tenancy"
    PRODUCT_TYPE = "productType"
    SERVICE_CODE = "serviceCode"
    USAGE_TYPE = "usageType"
    OPERATION = "operation"

    __str__ = str.__str__


NameSavingsPlanRateFilterOrStr: TypeAlias = Annotated[
    NameSavingsPlanRateFilter | str, open_enum_validator(NameSavingsPlanRateFilter)
]
