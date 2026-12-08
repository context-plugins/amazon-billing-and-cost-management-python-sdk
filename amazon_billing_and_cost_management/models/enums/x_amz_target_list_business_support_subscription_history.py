from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBusinessSupportSubscriptionHistory(str, Enum):
    AWS_BILLING_LIST_BUSINESS_SUPPORT_SUBSCRIPTION_HISTORY = "AWSBilling.ListBusinessSupportSubscriptionHistory"

    __str__ = str.__str__


XAmzTargetListBusinessSupportSubscriptionHistoryOrStr: TypeAlias = Annotated[
    XAmzTargetListBusinessSupportSubscriptionHistory | str,
    open_enum_validator(XAmzTargetListBusinessSupportSubscriptionHistory),
]
