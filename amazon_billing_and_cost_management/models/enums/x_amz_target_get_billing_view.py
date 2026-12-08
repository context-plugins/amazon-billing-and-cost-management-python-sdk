from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBillingView(str, Enum):
    AWS_BILLING_GET_BILLING_VIEW = "AWSBilling.GetBillingView"

    __str__ = str.__str__


XAmzTargetGetBillingViewOrStr: TypeAlias = Annotated[
    XAmzTargetGetBillingView | str, open_enum_validator(XAmzTargetGetBillingView)
]
