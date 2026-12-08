from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillEstimateLineItems(str, Enum):
    AWSBCM_PRICING_CALCULATOR_LIST_BILL_ESTIMATE_LINE_ITEMS = "AWSBCMPricingCalculator.ListBillEstimateLineItems"

    __str__ = str.__str__


XAmzTargetListBillEstimateLineItemsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillEstimateLineItems | str, open_enum_validator(XAmzTargetListBillEstimateLineItems)
]
