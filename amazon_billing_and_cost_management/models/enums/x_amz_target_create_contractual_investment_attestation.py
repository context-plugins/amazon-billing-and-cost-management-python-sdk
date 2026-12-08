from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateContractualInvestmentAttestation(str, Enum):
    AWS_BILLING_CREATE_CONTRACTUAL_INVESTMENT_ATTESTATION = "AWSBilling.CreateContractualInvestmentAttestation"

    __str__ = str.__str__


XAmzTargetCreateContractualInvestmentAttestationOrStr: TypeAlias = Annotated[
    XAmzTargetCreateContractualInvestmentAttestation | str,
    open_enum_validator(XAmzTargetCreateContractualInvestmentAttestation),
]
