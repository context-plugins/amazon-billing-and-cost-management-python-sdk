from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContractualInvestmentAttestations(str, Enum):
    AWS_BILLING_LIST_CONTRACTUAL_INVESTMENT_ATTESTATIONS = "AWSBilling.ListContractualInvestmentAttestations"

    __str__ = str.__str__


XAmzTargetListContractualInvestmentAttestationsOrStr: TypeAlias = Annotated[
    XAmzTargetListContractualInvestmentAttestations | str,
    open_enum_validator(XAmzTargetListContractualInvestmentAttestations),
]
