from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchDeleteBillScenarioUsageModification(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_DELETE_BILL_SCENARIO_USAGE_MODIFICATION = "AWSBCMPricingCalculator.BatchDeleteBillScenarioUsageModification"

    __str__ = str.__str__


XAmzTargetBatchDeleteBillScenarioUsageModificationOrStr: TypeAlias = Annotated[
    XAmzTargetBatchDeleteBillScenarioUsageModification | str,
    open_enum_validator(XAmzTargetBatchDeleteBillScenarioUsageModification),
]
