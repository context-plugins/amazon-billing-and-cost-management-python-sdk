from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceBillEstimateApi(str, Enum):
    AWSBCM_PRICING_CALCULATOR_CREATE_BILL_ESTIMATE = "AWSBCMPricingCalculator.CreateBillEstimate"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceBillEstimateApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceBillEstimateApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceBillEstimateApi),
]
