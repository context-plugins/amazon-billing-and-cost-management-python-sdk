from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceBillScenarioApi(str, Enum):
    AWSBCM_PRICING_CALCULATOR_CREATE_BILL_SCENARIO = "AWSBCMPricingCalculator.CreateBillScenario"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceBillScenarioApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceBillScenarioApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceBillScenarioApi),
]
