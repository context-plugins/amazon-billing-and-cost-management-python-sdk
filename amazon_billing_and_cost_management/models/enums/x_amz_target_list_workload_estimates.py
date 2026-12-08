from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWorkloadEstimates(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_WORKLOAD_ESTIMATES = "AWSBCMPricingCalculator.ListWorkloadEstimates"

    __str__ = str.__str__


XAmzTargetListWorkloadEstimatesOrStr: TypeAlias = Annotated[
    XAmzTargetListWorkloadEstimates | str, open_enum_validator(XAmzTargetListWorkloadEstimates)
]
