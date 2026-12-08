from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceBillingViewApi(str, Enum):
    AWS_BILLING_CREATE_BILLING_VIEW = "AWSBilling.CreateBillingView"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceBillingViewApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceBillingViewApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceBillingViewApi),
]
