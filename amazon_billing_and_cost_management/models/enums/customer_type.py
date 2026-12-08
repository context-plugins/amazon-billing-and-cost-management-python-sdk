from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomerType(str, Enum):
    """Customer type for your TRN in Israel. The value can be Business or Individual. Use Businessfor entities such as
    not-for-profit and financial institutions."""

    BUSINESS = "Business"
    INDIVIDUAL = "Individual"

    __str__ = str.__str__


CustomerTypeOrStr: TypeAlias = Annotated[CustomerType | str, open_enum_validator(CustomerType)]
