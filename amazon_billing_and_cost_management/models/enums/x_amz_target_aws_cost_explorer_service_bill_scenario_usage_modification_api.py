from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApi(str, Enum):
    AWSBCM_PRICING_CALCULATOR_BATCH_CREATE_BILL_SCENARIO_USAGE_MODIFICATION = "AWSBCMPricingCalculator.BatchCreateBillScenarioUsageModification"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceBillScenarioUsageModificationApi),
]
