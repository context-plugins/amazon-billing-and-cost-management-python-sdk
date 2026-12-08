from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SavingsPlanTypeDescribeSavingsPlansOfferingRatesRequest(str, Enum):
    COMPUTE = "Compute"
    EC2_INSTANCE = "EC2Instance"
    SAGE_MAKER = "SageMaker"
    DATABASE = "Database"

    __str__ = str.__str__


SavingsPlanTypeDescribeSavingsPlansOfferingRatesRequestOrStr: TypeAlias = Annotated[
    SavingsPlanTypeDescribeSavingsPlansOfferingRatesRequest | str,
    open_enum_validator(SavingsPlanTypeDescribeSavingsPlansOfferingRatesRequest),
]
