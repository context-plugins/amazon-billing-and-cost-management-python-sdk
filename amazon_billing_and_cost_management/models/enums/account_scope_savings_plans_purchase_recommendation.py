from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountScopeSavingsPlansPurchaseRecommendation(str, Enum):
    """The account scope that you want your recommendations for. Amazon Web Services calculates recommendations that
    include the management account and member accounts if the value is set to PAYER. If the value is LINKED,
    recommendations are calculated for individual member accounts only."""

    PAYER = "PAYER"
    LINKED = "LINKED"

    __str__ = str.__str__


AccountScopeSavingsPlansPurchaseRecommendationOrStr: TypeAlias = Annotated[
    AccountScopeSavingsPlansPurchaseRecommendation | str,
    open_enum_validator(AccountScopeSavingsPlansPurchaseRecommendation),
]
