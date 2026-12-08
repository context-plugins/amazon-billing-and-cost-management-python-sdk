from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillEstimates(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATES = "AWSBCMPricingCalculator.ListBillEstimates"

    __str__ = str.__str__


XAmzTargetListBillEstimatesOrStr: TypeAlias = Annotated[
    XAmzTargetListBillEstimates | str, open_enum_validator(XAmzTargetListBillEstimates)
]
