from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SectorTaxRegistration(str, Enum):
    """The industry that describes your business. For business-to-business (B2B) customers, specify Business. For
    business-to-consumer (B2C) customers, specify Individual. For business-to-government (B2G), specify Government. Note
    that certain values may not applicable for the request country. Please refer to country specific information in API
    document."""

    BUSINESS = "Business"
    INDIVIDUAL = "Individual"
    GOVERNMENT = "Government"

    __str__ = str.__str__


SectorTaxRegistrationOrStr: TypeAlias = Annotated[
    SectorTaxRegistration | str, open_enum_validator(SectorTaxRegistration)
]
