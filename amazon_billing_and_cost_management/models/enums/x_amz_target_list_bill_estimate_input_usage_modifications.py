from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillEstimateInputUsageModifications(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_INPUT_USAGE_MODIFICATIONS = "AWSBCMPricingCalculator.ListBillEstimateInputUsageModifications"

    __str__ = str.__str__


XAmzTargetListBillEstimateInputUsageModificationsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillEstimateInputUsageModifications | str,
    open_enum_validator(XAmzTargetListBillEstimateInputUsageModifications),
]
