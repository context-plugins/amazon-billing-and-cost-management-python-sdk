from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CancelContractualInvestmentAttestationRequest(SdkBaseModel):
    attestation_id: str = Field(alias="attestationId")
    """The identifier of the investment attestation to cancel."""

    contract_arn: str = Field(alias="contractArn")
    """The Amazon Resource Name (ARN) of the contract that contains the attested investment."""

    reason: str
    """The reason for the cancellation. This value can be 1 to 80 characters."""


class CancelContractualInvestmentAttestationRequestDict(TypedDict):
    attestation_id: str
    contract_arn: str
    reason: str
