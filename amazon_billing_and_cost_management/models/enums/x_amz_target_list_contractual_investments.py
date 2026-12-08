from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContractualInvestments(str, Enum):
    AWS_BILLING_LIST_CONTRACTUAL_INVESTMENTS = "AWSBilling.ListContractualInvestments"

    __str__ = str.__str__


XAmzTargetListContractualInvestmentsOrStr: TypeAlias = Annotated[
    XAmzTargetListContractualInvestments | str, open_enum_validator(XAmzTargetListContractualInvestments)
]
