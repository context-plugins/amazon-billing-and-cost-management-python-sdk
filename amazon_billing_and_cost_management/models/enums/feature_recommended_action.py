from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeatureRecommendedAction(str, Enum):
    """The feature associated with the recommended action."""

    ACCOUNT = "ACCOUNT"
    BUDGETS = "BUDGETS"
    COST_ANOMALY_DETECTION = "COST_ANOMALY_DETECTION"
    COST_OPTIMIZATION_HUB = "COST_OPTIMIZATION_HUB"
    FREE_TIER = "FREE_TIER"
    IAM = "IAM"
    PAYMENTS = "PAYMENTS"
    RESERVATIONS = "RESERVATIONS"
    SAVINGS_PLANS = "SAVINGS_PLANS"
    TAX_SETTINGS = "TAX_SETTINGS"

    __str__ = str.__str__


FeatureRecommendedActionOrStr: TypeAlias = Annotated[
    FeatureRecommendedAction | str, open_enum_validator(FeatureRecommendedAction)
]
