from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .investment_summary import InvestmentSummary, InvestmentSummaryDict


class ListContractualInvestmentSummariesResponse(SdkBaseModel):
    items: list[InvestmentSummary]
    """The list of investment summaries under the contract. It includes the investment name, maximum investment amount,
    and investment type. It does not provide investment details. Use this to know if the contract has investment terms
    and what type."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use on subsequent calls to retrieve the next set of results."""


class ListContractualInvestmentSummariesResponseDict(TypedDict):
    items: list[InvestmentSummaryDict]
    next_token: NotRequired[str]
