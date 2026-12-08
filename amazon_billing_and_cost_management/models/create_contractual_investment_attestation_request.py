from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .additional_recipient import AdditionalRecipient, AdditionalRecipientDict
from .approver_details import ApproverDetails, ApproverDetailsDict
from .attestation_details import AttestationDetails, AttestationDetailsDict


class CreateContractualInvestmentAttestationRequest(SdkBaseModel):
    contract_arn: str = Field(alias="contractArn")
    """The Amazon Resource Name (ARN) of the contract that contains the investment being attested."""

    investment_summary_id: str = Field(alias="investmentSummaryId")
    """The identifier of the investment summary being attested. This is the parent to the investmentId."""

    investment_id: str = Field(alias="investmentId")
    """The identifier of the investment (outcome) being attested."""

    contract_document_id: str = Field(alias="contractDocumentId")
    """The contract ID from the contract document, located in the top-right corner of the private pricing contract
    pages. This value confirms that you have access to the contract."""

    approver_details: ApproverDetails = Field(alias="approverDetails")
    investment_disbursed_at: Optional[str] = Field(default=UNSET, alias="investmentDisbursedAt")
    """The date on which the investment is disbursed to the investment accounts. The disbursement date is subject to
    review timelines."""

    attestation_details: AttestationDetails = Field(alias="attestationDetails")
    additional_recipients: Optional[list[AdditionalRecipient]] = Field(default=UNSET, alias="additionalRecipients")
    """The email addresses to copy as viewers on the executive approval request."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a
    request that completed successfully using the same client token and parameters, the retry completes without
    performing any further actions."""


class CreateContractualInvestmentAttestationRequestDict(TypedDict):
    contract_arn: str
    investment_summary_id: str
    investment_id: str
    contract_document_id: str
    approver_details: ApproverDetailsDict
    investment_disbursed_at: NotRequired[str]
    attestation_details: AttestationDetailsDict
    additional_recipients: NotRequired[list[AdditionalRecipientDict]]
    client_token: NotRequired[str]
