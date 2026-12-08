from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContractInformation(str, Enum):
    AWS_BILLING_GET_CONTRACT_INFORMATION = "AWSBilling.GetContractInformation"

    __str__ = str.__str__


XAmzTargetGetContractInformationOrStr: TypeAlias = Annotated[
    XAmzTargetGetContractInformation | str, open_enum_validator(XAmzTargetGetContractInformation)
]
