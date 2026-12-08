from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .amount import Amount, AmountDict


class InvestmentDistribution(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The recipient Amazon Web Services account ID that receives this portion of the investment. This must be one of
    the eligible investment accounts on the contract."""

    investment_amount: Amount = Field(alias="investmentAmount")


class InvestmentDistributionDict(TypedDict):
    account_id: str
    investment_amount: AmountDict
