from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attestation_value import AttestationValue, AttestationValueDict
from .investment_distribution import InvestmentDistribution, InvestmentDistributionDict


class AttestationDetails(SdkBaseModel):
    attestation_value: AttestationValue = Field(alias="attestationValue")
    """Exactly one member is set."""

    investment_distributions: Optional[list[InvestmentDistribution]] = Field(
        default=UNSET, alias="investmentDistributions"
    )
    """The distribution of the resulting investment across the eligible investment accounts on the contract. If you omit
    this value, the full investment is allocated to the single eligible investment account on the contract. This value
    is required when multiple investment accounts are eligible. When you provide this value, the sum of all
    distributions must equal the resulting monetary investment value (the attested amount, or the value computed from
    the attested quantities using the investment multipliers). The list contains at most 200 distributions."""


class AttestationDetailsDict(TypedDict):
    attestation_value: AttestationValueDict
    investment_distributions: NotRequired[list[InvestmentDistributionDict]]
