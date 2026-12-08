from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisassociateContract(str, Enum):
    AWS_BILLING_DISASSOCIATE_CONTRACT = "AWSBilling.DisassociateContract"

    __str__ = str.__str__


XAmzTargetDisassociateContractOrStr: TypeAlias = Annotated[
    XAmzTargetDisassociateContract | str, open_enum_validator(XAmzTargetDisassociateContract)
]
