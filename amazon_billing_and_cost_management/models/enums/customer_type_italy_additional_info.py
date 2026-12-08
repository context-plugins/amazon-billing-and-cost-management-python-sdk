from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomerTypeItalyAdditionalInfo(str, Enum):
    """The customer type for tax registration in Italy. Valid values are Business or Individual."""

    BUSINESS = "Business"
    INDIVIDUAL = "Individual"

    __str__ = str.__str__


CustomerTypeItalyAdditionalInfoOrStr: TypeAlias = Annotated[
    CustomerTypeItalyAdditionalInfo | str, open_enum_validator(CustomerTypeItalyAdditionalInfo)
]
