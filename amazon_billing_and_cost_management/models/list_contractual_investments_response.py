from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .investment import Investment, InvestmentDict


class ListContractualInvestmentsResponse(SdkBaseModel):
    items: list[Investment]
    """The list of investments for the investment summary."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use on subsequent calls to retrieve the next set of results."""


class ListContractualInvestmentsResponseDict(TypedDict):
    items: list[InvestmentDict]
    next_token: NotRequired[str]
