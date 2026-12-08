from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCredit(str, Enum):
    """The type of the custom line item that indicates whether the charge is a fee or credit."""

    CREDIT = "CREDIT"
    FEE = "FEE"

    __str__ = str.__str__


TypeCreditOrStr: TypeAlias = Annotated[TypeCredit | str, open_enum_validator(TypeCredit)]
