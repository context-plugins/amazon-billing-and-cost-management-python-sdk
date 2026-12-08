from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSavingsPlanOfferingRateFilterElement(str, Enum):
    """The filter name."""

    REGION = "region"
    INSTANCE_FAMILY = "instanceFamily"
    INSTANCE_TYPE = "instanceType"
    PRODUCT_DESCRIPTION = "productDescription"
    TENANCY = "tenancy"
    PRODUCT_ID = "productId"

    __str__ = str.__str__


NameSavingsPlanOfferingRateFilterElementOrStr: TypeAlias = Annotated[
    NameSavingsPlanOfferingRateFilterElement | str, open_enum_validator(NameSavingsPlanOfferingRateFilterElement)
]
