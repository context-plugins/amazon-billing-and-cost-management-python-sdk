from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteWorkloadEstimate(str, Enum):
    AWSBCM_PRICING_CALCULATOR_DELETE_WORKLOAD_ESTIMATE = "AWSBCMPricingCalculator.DeleteWorkloadEstimate"

    __str__ = str.__str__


XAmzTargetDeleteWorkloadEstimateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteWorkloadEstimate | str, open_enum_validator(XAmzTargetDeleteWorkloadEstimate)
]
