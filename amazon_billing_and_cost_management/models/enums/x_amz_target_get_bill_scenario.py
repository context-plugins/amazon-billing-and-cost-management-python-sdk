from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBillScenario(str, Enum):
    AWSBCM_PRICING_CALCULATOR_GET_BILL_SCENARIO = "AWSBCMPricingCalculator.GetBillScenario"

    __str__ = str.__str__


XAmzTargetGetBillScenarioOrStr: TypeAlias = Annotated[
    XAmzTargetGetBillScenario | str, open_enum_validator(XAmzTargetGetBillScenario)
]
