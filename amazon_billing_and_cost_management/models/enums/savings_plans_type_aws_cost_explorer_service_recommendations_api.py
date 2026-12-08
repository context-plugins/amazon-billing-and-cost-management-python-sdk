from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsPlansTypeAwsCostExplorerServiceRecommendationsApi(str, Enum):
    """The Savings Plans recommendation type that's requested."""

    COMPUTE_SP = "COMPUTE_SP"
    EC2_INSTANCE_SP = "EC2_INSTANCE_SP"
    SAGEMAKER_SP = "SAGEMAKER_SP"
    DATABASE_SP = "DATABASE_SP"

    __str__ = str.__str__


SavingsPlansTypeAwsCostExplorerServiceRecommendationsApiOrStr: TypeAlias = Annotated[
    SavingsPlansTypeAwsCostExplorerServiceRecommendationsApi | str,
    open_enum_validator(SavingsPlansTypeAwsCostExplorerServiceRecommendationsApi),
]
