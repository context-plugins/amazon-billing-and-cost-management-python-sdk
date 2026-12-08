from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListWorkloadEstimateUsage(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_WORKLOAD_ESTIMATE_USAGE = "AWSBCMPricingCalculator.ListWorkloadEstimateUsage"

    __str__ = str.__str__


XAmzTargetListWorkloadEstimateUsageOrStr: TypeAlias = Annotated[
    XAmzTargetListWorkloadEstimateUsage | str, open_enum_validator(XAmzTargetListWorkloadEstimateUsage)
]
