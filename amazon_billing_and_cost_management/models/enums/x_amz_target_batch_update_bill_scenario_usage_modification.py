from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetBatchUpdateBillScenarioUsageModification(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_UPDATE_BILL_SCENARIO_USAGE_MODIFICATION = "AWSBCMPricingCalculator.BatchUpdateBillScenarioUsageModification"

    __str__ = str.__str__


XAmzTargetBatchUpdateBillScenarioUsageModificationOrStr: TypeAlias = Annotated[
    XAmzTargetBatchUpdateBillScenarioUsageModification | str,
    open_enum_validator(XAmzTargetBatchUpdateBillScenarioUsageModification),
]
