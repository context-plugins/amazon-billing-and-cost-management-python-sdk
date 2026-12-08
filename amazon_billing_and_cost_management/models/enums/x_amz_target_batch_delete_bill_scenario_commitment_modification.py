from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDeleteBillScenarioCommitmentModification(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_BILL_SCENARIO_COMMITMENT_MODIFICATION = "AWSBCMPricingCalculator.BatchDeleteBillScenarioCommitmentModification"

    __str__ = str.__str__


XAmzTargetBatchDeleteBillScenarioCommitmentModificationOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDeleteBillScenarioCommitmentModification | str,
    open_enum_validator(XAmzTargetBatchDeleteBillScenarioCommitmentModification),
]
