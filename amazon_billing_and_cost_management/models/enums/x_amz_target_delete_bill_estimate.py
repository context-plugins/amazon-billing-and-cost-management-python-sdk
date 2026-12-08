from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBillEstimate(str, Enum):
    AWSBCM_PRICING_CALCULATOR_DELETE_BILL_ESTIMATE = "AWSBCMPricingCalculator.DeleteBillEstimate"

    __str__ = str.__str__


XAmzTargetDeleteBillEstimateOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBillEstimate | str, open_enum_validator(XAmzTargetDeleteBillEstimate)
]
