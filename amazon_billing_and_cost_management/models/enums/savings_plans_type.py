from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsPlansType(str, Enum):
    """The Savings Plans type."""

    COMPUTE_SP = "COMPUTE_SP"
    EC2_INSTANCE_SP = "EC2_INSTANCE_SP"
    SAGEMAKER_SP = "SAGEMAKER_SP"
    DATABASE_SP = "DATABASE_SP"

    __str__ = str.__str__


SavingsPlansTypeOrStr: TypeAlias = Annotated[SavingsPlansType | str, open_enum_validator(SavingsPlansType)]
