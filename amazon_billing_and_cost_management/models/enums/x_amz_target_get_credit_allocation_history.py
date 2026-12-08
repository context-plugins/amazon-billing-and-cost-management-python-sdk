from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetCreditAllocationHistory(str, Enum):
    AWS_BILLING_GET_CREDIT_ALLOCATION_HISTORY = "AWSBilling.GetCreditAllocationHistory"

    __str__ = str.__str__


XAmzTargetGetCreditAllocationHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetGetCreditAllocationHistory | str, open_enum_validator(XAmzTargetGetCreditAllocationHistory)
]
