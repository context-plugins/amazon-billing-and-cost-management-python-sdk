from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlanTypeDescribeSavingsPlansOfferingsRequest(str, Enum):
    COMPUTE = "Compute"
    EC2_INSTANCE = "EC2Instance"
    SAGE_MAKER = "SageMaker"
    DATABASE = "Database"

    __str__ = str.__str__


PlanTypeDescribeSavingsPlansOfferingsRequestOrStr: TypeAlias = Annotated[
    PlanTypeDescribeSavingsPlansOfferingsRequest | str,
    open_enum_validator(PlanTypeDescribeSavingsPlansOfferingsRequest),
]
