from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetEnterpriseSupportContractDetails(str, Enum):
    AWS_BILLING_GET_ENTERPRISE_SUPPORT_CONTRACT_DETAILS = "AWSBilling.GetEnterpriseSupportContractDetails"

    __str__ = str.__str__


XAmzTargetGetEnterpriseSupportContractDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetEnterpriseSupportContractDetails | str,
    open_enum_validator(XAmzTargetGetEnterpriseSupportContractDetails),
]
