from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContracts(str, Enum):
    AWS_BILLING_LIST_CONTRACTS = "AWSBilling.ListContracts"

    __str__ = str.__str__


XAmzTargetListContractsOrStr: TypeAlias = Annotated[
    XAmzTargetListContracts | str, open_enum_validator(XAmzTargetListContracts)
]
