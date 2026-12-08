from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApi(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_BILL_SCENARIO_COMMITMENT_MODIFICATION = "AWSBCMPricingCalculator.BatchCreateBillScenarioCommitmentModification"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceBillScenarioCommitmentModificationApi),
]
