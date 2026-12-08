from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amount import Amount, AmountDict
from .enums.investment_type import InvestmentTypeOrStr


class InvestmentSummary(SdkBaseModel):
    investment_summary_id: str = Field(alias="investmentSummaryId")
    """The identifier of the investment summary. Pass this value to ListContractualInvestments to list the investments
    within the summary, and to CreateContractualInvestmentAttestation to attest an investment. This value is 1–36
    characters."""

    investment_name: str = Field(alias="investmentName")
    """The name of the investment summary, used to reference the investment against a term in the physical contract.
    This value is 1–400 characters."""

    investment_type: InvestmentTypeOrStr = Field(alias="investmentType")
    """The type of the investment summary. Valid values are MILESTONE_BASED and OUTCOME_BASED. OUTCOME_BASED investments
    can be attested to, upon completion of outcomes. MILESTONE_BASED are automatically triggered by Amazon Web Services,
    based on the time schedule in the contract."""

    max_allowed_investment_disbursement_value: Optional[Amount] = Field(
        default=UNSET, alias="maxAllowedInvestmentDisbursementValue"
    )


class InvestmentSummaryDict(TypedDict):
    investment_summary_id: str
    investment_name: str
    investment_type: InvestmentTypeOrStr
    max_allowed_investment_disbursement_value: NotRequired[AmountDict]
