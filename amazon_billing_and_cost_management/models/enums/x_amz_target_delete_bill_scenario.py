from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBillScenario(str, Enum):
    AWSBCM_PRICING_CALCULATOR_DELETE_BILL_SCENARIO = "AWSBCMPricingCalculator.DeleteBillScenario"

    __str__ = str.__str__


XAmzTargetDeleteBillScenarioOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBillScenario | str, open_enum_validator(XAmzTargetDeleteBillScenario)
]
