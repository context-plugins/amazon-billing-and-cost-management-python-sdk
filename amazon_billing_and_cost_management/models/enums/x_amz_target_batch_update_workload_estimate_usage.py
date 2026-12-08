from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchUpdateWorkloadEstimateUsage(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_WORKLOAD_ESTIMATE_USAGE = "AWSBCMPricingCalculator.BatchUpdateWorkloadEstimateUsage"

    __str__ = str.__str__


XAmzTargetBatchUpdateWorkloadEstimateUsageOrStr: TypeAlias = Annotated[
    XAmzTargetBatchUpdateWorkloadEstimateUsage | str, open_enum_validator(XAmzTargetBatchUpdateWorkloadEstimateUsage)
]
