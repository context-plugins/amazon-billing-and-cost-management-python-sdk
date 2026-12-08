from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contract_summary import ContractSummary, ContractSummaryDict


class ListContractsResponse(SdkBaseModel):
    items: list[ContractSummary]
    """The list of contracts that your Amazon Web Services account is an eligible payer account of."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use on subsequent calls to retrieve the next set of results."""


class ListContractsResponseDict(TypedDict):
    items: list[ContractSummaryDict]
    next_token: NotRequired[str]
