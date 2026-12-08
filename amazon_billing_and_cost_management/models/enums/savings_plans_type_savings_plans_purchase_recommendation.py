from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsPlansTypeSavingsPlansPurchaseRecommendation(str, Enum):
    """The requested Savings Plans recommendation type."""

    COMPUTE_SP = "COMPUTE_SP"
    EC2_INSTANCE_SP = "EC2_INSTANCE_SP"
    SAGEMAKER_SP = "SAGEMAKER_SP"
    DATABASE_SP = "DATABASE_SP"

    __str__ = str.__str__


SavingsPlansTypeSavingsPlansPurchaseRecommendationOrStr: TypeAlias = Annotated[
    SavingsPlansTypeSavingsPlansPurchaseRecommendation | str,
    open_enum_validator(SavingsPlansTypeSavingsPlansPurchaseRecommendation),
]
