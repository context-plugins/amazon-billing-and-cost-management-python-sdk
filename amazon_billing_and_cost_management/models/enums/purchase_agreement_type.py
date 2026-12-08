from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PurchaseAgreementType(str, Enum):
    """The type of purchase agreement (e.g., Reserved Instance, Savings Plan)."""

    SAVINGS_PLANS = "SAVINGS_PLANS"
    RESERVED_INSTANCE = "RESERVED_INSTANCE"

    __str__ = str.__str__


PurchaseAgreementTypeOrStr: TypeAlias = Annotated[
    PurchaseAgreementType | str, open_enum_validator(PurchaseAgreementType)
]
