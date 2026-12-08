from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaxRegistrationNumberTypeUzbekistanAdditionalInfo(str, Enum):
    """The tax registration number type. The tax registration number type valid values are Business and Individual."""

    BUSINESS = "Business"
    INDIVIDUAL = "Individual"

    __str__ = str.__str__


TaxRegistrationNumberTypeUzbekistanAdditionalInfoOrStr: TypeAlias = Annotated[
    TaxRegistrationNumberTypeUzbekistanAdditionalInfo | str,
    open_enum_validator(TaxRegistrationNumberTypeUzbekistanAdditionalInfo),
]
