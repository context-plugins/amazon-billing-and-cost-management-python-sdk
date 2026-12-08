from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApi(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_WORKLOAD_ESTIMATE_USAGE = "AWSBCMPricingCalculator.BatchCreateWorkloadEstimateUsage"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceWorkloadEstimateUsageApi),
]
