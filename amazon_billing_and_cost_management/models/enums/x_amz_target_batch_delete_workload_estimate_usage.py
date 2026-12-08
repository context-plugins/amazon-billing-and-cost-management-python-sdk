from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDeleteWorkloadEstimateUsage(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_WORKLOAD_ESTIMATE_USAGE = "AWSBCMPricingCalculator.BatchDeleteWorkloadEstimateUsage"

    __str__ = str.__str__


XAmzTargetBatchDeleteWorkloadEstimateUsageOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDeleteWorkloadEstimateUsage | str, open_enum_validator(XAmzTargetBatchDeleteWorkloadEstimateUsage)
]
