from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetWorkloadEstimate(str, Enum):
    AWSBCM_PRICING_CALCULATOR_GET_WORKLOAD_ESTIMATE = "AWSBCMPricingCalculator.GetWorkloadEstimate"

    __str__ = str.__str__


XAmzTargetGetWorkloadEstimateOrStr: TypeAlias = Annotated[
    XAmzTargetGetWorkloadEstimate | str, open_enum_validator(XAmzTargetGetWorkloadEstimate)
]
