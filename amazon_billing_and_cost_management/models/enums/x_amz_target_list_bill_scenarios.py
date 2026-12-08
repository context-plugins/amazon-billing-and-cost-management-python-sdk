from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillScenarios(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_SCENARIOS = "AWSBCMPricingCalculator.ListBillScenarios"

    __str__ = str.__str__


XAmzTargetListBillScenariosOrStr: TypeAlias = Annotated[
    XAmzTargetListBillScenarios | str, open_enum_validator(XAmzTargetListBillScenarios)
]
