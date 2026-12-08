from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillScenarioCommitmentModifications(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIO_COMMITMENT_MODIFICATIONS = "AWSBCMPricingCalculator.ListBillScenarioCommitmentModifications"

    __str__ = str.__str__


XAmzTargetListBillScenarioCommitmentModificationsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillScenarioCommitmentModifications | str,
    open_enum_validator(XAmzTargetListBillScenarioCommitmentModifications),
]
