from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchUpdateBillScenarioCommitmentModification(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_BILL_SCENARIO_COMMITMENT_MODIFICATION = "AWSBCMPricingCalculator.BatchUpdateBillScenarioCommitmentModification"

    __str__ = str.__str__


XAmzTargetBatchUpdateBillScenarioCommitmentModificationOrStr: TypeAlias = Annotated[
    XAmzTargetBatchUpdateBillScenarioCommitmentModification | str,
    open_enum_validator(XAmzTargetBatchUpdateBillScenarioCommitmentModification),
]
