from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSourceViewsForBillingView(str, Enum):
    AWS_BILLING_LIST_SOURCE_VIEWS_FOR_BILLING_VIEW = "AWSBilling.ListSourceViewsForBillingView"

    __str__ = str.__str__


XAmzTargetListSourceViewsForBillingViewOrStr: TypeAlias = Annotated[
    XAmzTargetListSourceViewsForBillingView | str, open_enum_validator(XAmzTargetListSourceViewsForBillingView)
]
