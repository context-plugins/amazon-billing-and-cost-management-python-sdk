from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApi(str, Enum):
    AWS_BILLING_CANCEL_CONTRACTUAL_INVESTMENT_ATTESTATION = "AWSBilling.CancelContractualInvestmentAttestation"

    __str__ = str.__str__


XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApi | str,
    open_enum_validator(XAmzTargetAwsCostExplorerServiceContractualInvestmentAttestationApi),
]
