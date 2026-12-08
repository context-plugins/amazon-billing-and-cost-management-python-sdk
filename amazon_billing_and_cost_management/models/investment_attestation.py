from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amount import Amount, AmountDict
from .enums.attestation_status import AttestationStatusOrStr
from .investment_distribution import InvestmentDistribution, InvestmentDistributionDict


class InvestmentAttestation(SdkBaseModel):
    attestation_id: str = Field(alias="attestationId")
    """The identifier of the attestation. This value is returned by CreateContractualInvestmentAttestation and is used
    to cancel the attestation with CancelContractualInvestmentAttestation. This value is 1–36 characters."""

    investment_name: str = Field(alias="investmentName")
    """The name of the investment summary that contains the attested outcome. This value is 1–400 characters."""

    outcome_description: str = Field(alias="outcomeDescription")
    """The description of the attested outcome. This value is 1–2048 characters."""

    investment_summary_id: str = Field(alias="investmentSummaryId")
    """The identifier of the investment summary that was attested, as returned by ListContractualInvestmentSummaries."""

    investment_id: str = Field(alias="investmentId")
    """The identifier of the investment that was attested, as returned by ListContractualInvestments."""

    attested_at: str = Field(alias="attestedAt")
    """The date on which the attestation was submitted."""

    updated_at: str = Field(alias="updatedAt")
    """The date on which the attestation was last updated."""

    attestation_status: AttestationStatusOrStr = Field(alias="attestationStatus")
    """The current status of the attestation. Valid values are PENDING_REVIEW, PENDING_C_LEVEL_APPROVAL,
    PENDING_CANCELLATION, REJECTED, CANCELLED, and DISBURSED. The values DISBURSED, REJECTED, and CANCELLED are
    terminal. The other values indicate the attestation is still in progress."""

    investment_disbursed_at: Optional[str] = Field(default=UNSET, alias="investmentDisbursedAt")
    """The start date on which the investment is disbursed to the investment accounts. This is not the same as the time
    of disbursement, but reflects the date you submitted with the attestation."""

    attested_value: Optional[Amount] = Field(default=UNSET, alias="attestedValue")
    investment_distributions: Optional[list[InvestmentDistribution]] = Field(
        default=UNSET, alias="investmentDistributions"
    )
    """The distribution of the attested investment across the eligible investment accounts. The list contains at most
    200 distributions."""

    rejection_reasons: Optional[list[str]] = Field(default=UNSET, alias="rejectionReasons")
    """The reasons the attestation was rejected. This value is present only when attestationStatus is REJECTED. The list
    contains at most 30 reasons."""

    is_cancellable: Optional[bool] = Field(default=UNSET, alias="isCancellable")
    """Indicates whether the attestation can be canceled with CancelContractualInvestmentAttestation."""


class InvestmentAttestationDict(TypedDict):
    attestation_id: str
    investment_name: str
    outcome_description: str
    investment_summary_id: str
    investment_id: str
    attested_at: str
    updated_at: str
    attestation_status: AttestationStatusOrStr
    investment_disbursed_at: NotRequired[str]
    attested_value: NotRequired[AmountDict]
    investment_distributions: NotRequired[list[InvestmentDistributionDict]]
    rejection_reasons: NotRequired[list[str]]
    is_cancellable: NotRequired[bool]
