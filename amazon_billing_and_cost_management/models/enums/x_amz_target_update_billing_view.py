from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateBillingView(str, Enum):
    AWS_BILLING_UPDATE_BILLING_VIEW = "AWSBilling.UpdateBillingView"

    __str__ = str.__str__


XAmzTargetUpdateBillingViewOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateBillingView | str, open_enum_validator(XAmzTargetUpdateBillingView)
]
