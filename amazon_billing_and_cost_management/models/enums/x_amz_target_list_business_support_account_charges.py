from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBusinessSupportAccountCharges(str, Enum):
    AWS_BILLING_LIST_BUSINESS_SUPPORT_ACCOUNT_CHARGES = "AWSBilling.ListBusinessSupportAccountCharges"

    __str__ = str.__str__


XAmzTargetListBusinessSupportAccountChargesOrStr: TypeAlias = Annotated[
    XAmzTargetListBusinessSupportAccountCharges | str, open_enum_validator(XAmzTargetListBusinessSupportAccountCharges)
]
