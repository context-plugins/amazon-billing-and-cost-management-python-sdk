from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBillEstimate(str, Enum):
    AWSBCM_PRICING_CALCULATOR_GET_BILL_ESTIMATE = "AWSBCMPricingCalculator.GetBillEstimate"

    __str__ = str.__str__


XAmzTargetGetBillEstimateOrStr: TypeAlias = Annotated[
    XAmzTargetGetBillEstimate | str, open_enum_validator(XAmzTargetGetBillEstimate)
]
