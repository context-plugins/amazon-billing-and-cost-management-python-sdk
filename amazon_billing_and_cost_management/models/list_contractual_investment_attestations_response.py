from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .investment_attestation import InvestmentAttestation, InvestmentAttestationDict


class ListContractualInvestmentAttestationsResponse(SdkBaseModel):
    items: list[InvestmentAttestation]
    """The list of investment attestations submitted under the contract."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use on subsequent calls to retrieve the next set of results."""


class ListContractualInvestmentAttestationsResponseDict(TypedDict):
    items: list[InvestmentAttestationDict]
    next_token: NotRequired[str]
