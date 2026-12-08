from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTaxExemption(str, Enum):
    """The tax exemption status."""

    NONE = "None"
    VALID = "Valid"
    EXPIRED = "Expired"
    PENDING = "Pending"

    __str__ = str.__str__


StatusTaxExemptionOrStr: TypeAlias = Annotated[StatusTaxExemption | str, open_enum_validator(StatusTaxExemption)]
