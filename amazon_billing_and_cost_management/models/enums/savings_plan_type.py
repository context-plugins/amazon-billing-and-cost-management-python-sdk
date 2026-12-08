from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsPlanType(str, Enum):
    """The plan type."""

    COMPUTE = "Compute"
    EC2_INSTANCE = "EC2Instance"
    SAGE_MAKER = "SageMaker"
    DATABASE = "Database"

    __str__ = str.__str__


SavingsPlanTypeOrStr: TypeAlias = Annotated[SavingsPlanType | str, open_enum_validator(SavingsPlanType)]
