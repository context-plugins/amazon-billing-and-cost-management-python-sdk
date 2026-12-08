from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBillScenario(str, Enum):
    AWSBCM_PRICING_CALCULATOR_UPDATE_BILL_SCENARIO = "AWSBCMPricingCalculator.UpdateBillScenario"

    __str__ = str.__str__


XAmzTargetUpdateBillScenarioOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBillScenario | str, open_enum_validator(XAmzTargetUpdateBillScenario)
]
