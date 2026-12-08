from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateWorkloadEstimate(str, Enum):
    AWSBCM_PRICING_CALCULATOR_UPDATE_WORKLOAD_ESTIMATE = "AWSBCMPricingCalculator.UpdateWorkloadEstimate"

    __str__ = str.__str__


XAmzTargetUpdateWorkloadEstimateOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateWorkloadEstimate | str, open_enum_validator(XAmzTargetUpdateWorkloadEstimate)
]
