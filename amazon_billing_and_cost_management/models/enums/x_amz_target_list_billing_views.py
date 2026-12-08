from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillingViews(str, Enum):
    AWS_BILLING_LIST_BILLING_VIEWS = "AWSBilling.ListBillingViews"

    __str__ = str.__str__


XAmzTargetListBillingViewsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillingViews | str, open_enum_validator(XAmzTargetListBillingViews)
]
