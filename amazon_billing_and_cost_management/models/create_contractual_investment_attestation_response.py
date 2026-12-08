from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateContractualInvestmentAttestationResponse(SdkBaseModel):
    attestation_id: str = Field(alias="attestationId")
    """The identifier of the submitted attestation."""


class CreateContractualInvestmentAttestationResponseDict(TypedDict):
    attestation_id: str
