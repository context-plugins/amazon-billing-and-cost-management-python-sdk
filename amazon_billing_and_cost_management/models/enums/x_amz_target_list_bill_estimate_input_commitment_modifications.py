from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillEstimateInputCommitmentModifications(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_INPUT_COMMITMENT_MODIFICATIONS = "AWSBCMPricingCalculator.ListBillEstimateInputCommitmentModifications"

    __str__ = str.__str__


XAmzTargetListBillEstimateInputCommitmentModificationsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillEstimateInputCommitmentModifications | str,
    open_enum_validator(XAmzTargetListBillEstimateInputCommitmentModifications),
]
