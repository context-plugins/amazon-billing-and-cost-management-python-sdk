from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceWorkloadEstimateApi(str, Enum):
    AWSBCM_PRICING_CALCULATOR_CREATE_WORKLOAD_ESTIMATE = "AWSBCMPricingCalculator.CreateWorkloadEstimate"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceWorkloadEstimateApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceWorkloadEstimateApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceWorkloadEstimateApi),
]
