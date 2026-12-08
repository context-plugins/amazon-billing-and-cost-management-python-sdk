from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionTypeGetRecommendationResponse(str, Enum):
    """The type of action you can take by adopting the recommendation."""

    RIGHTSIZE = "Rightsize"
    STOP = "Stop"
    UPGRADE = "Upgrade"
    PURCHASE_SAVINGS_PLANS = "PurchaseSavingsPlans"
    PURCHASE_RESERVED_INSTANCES = "PurchaseReservedInstances"
    MIGRATE_TO_GRAVITON = "MigrateToGraviton"
    DELETE = "Delete"
    SCALE_IN = "ScaleIn"

    __str__ = str.__str__


ActionTypeGetRecommendationResponseOrStr: TypeAlias = Annotated[
    ActionTypeGetRecommendationResponse | str, open_enum_validator(ActionTypeGetRecommendationResponse)
]
