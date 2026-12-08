from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteBillingView(str, Enum):
    AWS_BILLING_DELETE_BILLING_VIEW = "AWSBilling.DeleteBillingView"

    __str__ = str.__str__


XAmzTargetDeleteBillingViewOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteBillingView | str, open_enum_validator(XAmzTargetDeleteBillingView)
]
