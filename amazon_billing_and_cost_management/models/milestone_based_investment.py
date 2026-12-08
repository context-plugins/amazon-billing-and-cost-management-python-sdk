from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .amount import Amount, AmountDict


class MilestoneBasedInvestment(SdkBaseModel):
    investment_id: str = Field(alias="investmentId")
    """The identifier of the investment, as returned by ListContractualInvestments. This value is 1–36 characters."""

    investment_value: Amount = Field(alias="investmentValue")
    investment_disbursed_at: str = Field(alias="investmentDisbursedAt")
    """The date on which the investment is disbursed to the investment accounts."""


class MilestoneBasedInvestmentDict(TypedDict):
    investment_id: str
    investment_value: AmountDict
    investment_disbursed_at: str
