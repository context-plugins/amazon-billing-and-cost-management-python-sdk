from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillScenarioUsageModifications(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIO_USAGE_MODIFICATIONS = "AWSBCMPricingCalculator.ListBillScenarioUsageModifications"

    __str__ = str.__str__


XAmzTargetListBillScenarioUsageModificationsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillScenarioUsageModifications | str,
    open_enum_validator(XAmzTargetListBillScenarioUsageModifications),
]
