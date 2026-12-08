from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEnterpriseSupportLinkedAccountCharges(str, Enum):
    AWS_BILLING_LIST_ENTERPRISE_SUPPORT_LINKED_ACCOUNT_CHARGES = "AWSBilling.ListEnterpriseSupportLinkedAccountCharges"

    __str__ = str.__str__


XAmzTargetListEnterpriseSupportLinkedAccountChargesOrStr: TypeAlias = Annotated[
    XAmzTargetListEnterpriseSupportLinkedAccountCharges | str,
    open_enum_validator(XAmzTargetListEnterpriseSupportLinkedAccountCharges),
]
