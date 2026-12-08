from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountScopeReservationPurchaseRecommendation(str, Enum):
    """The account scope that Amazon Web Services recommends that you purchase this instance for. For example, you can
    purchase this reservation for an entire organization in Amazon Web Services Organizations."""

    PAYER = "PAYER"
    LINKED = "LINKED"

    __str__ = str.__str__


AccountScopeReservationPurchaseRecommendationOrStr: TypeAlias = Annotated[
    AccountScopeReservationPurchaseRecommendation | str,
    open_enum_validator(AccountScopeReservationPurchaseRecommendation),
]
