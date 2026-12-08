from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameSavingsPlanRateProperty(str, Enum):
    """The property name."""

    REGION = "region"
    INSTANCE_TYPE = "instanceType"
    INSTANCE_FAMILY = "instanceFamily"
    PRODUCT_DESCRIPTION = "productDescription"
    TENANCY = "tenancy"

    __str__ = str.__str__


NameSavingsPlanRatePropertyOrStr: TypeAlias = Annotated[
    NameSavingsPlanRateProperty | str, open_enum_validator(NameSavingsPlanRateProperty)
]
