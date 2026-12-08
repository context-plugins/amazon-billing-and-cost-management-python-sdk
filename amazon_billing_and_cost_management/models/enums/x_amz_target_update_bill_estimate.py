from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBillEstimate(str, Enum):
    AWSBCM_PRICING_CALCULATOR_UPDATE_BILL_ESTIMATE = "AWSBCMPricingCalculator.UpdateBillEstimate"

    __str__ = str.__str__


XAmzTargetUpdateBillEstimateOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBillEstimate | str, open_enum_validator(XAmzTargetUpdateBillEstimate)
]
