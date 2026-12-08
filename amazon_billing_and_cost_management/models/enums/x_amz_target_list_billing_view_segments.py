from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBillingViewSegments(str, Enum):
    AWS_BILLING_LIST_BILLING_VIEW_SEGMENTS = "AWSBilling.ListBillingViewSegments"

    __str__ = str.__str__


XAmzTargetListBillingViewSegmentsOrStr: TypeAlias = Annotated[
    XAmzTargetListBillingViewSegments | str, open_enum_validator(XAmzTargetListBillingViewSegments)
]
