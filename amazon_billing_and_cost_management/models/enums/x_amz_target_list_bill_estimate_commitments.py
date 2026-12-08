from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillEstimateCommitments(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_COMMITMENTS = "AWSBCMPricingCalculator.ListBillEstimateCommitments"

    __str__ = str.__str__


XAmzTargetListBillEstimateCommitmentsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillEstimateCommitments | str, open_enum_validator(XAmzTargetListBillEstimateCommitments)
]
