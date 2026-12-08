from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListContractualInvestmentAttestationsRequest(SdkBaseModel):
    contract_arn: str = Field(alias="contractArn")
    """The Amazon Resource Name (ARN) of the contract whose attestations you want to list."""

    investment_summary_id: Optional[str] = Field(default=UNSET, alias="investmentSummaryId")
    """The identifier of a specific investment summary to filter the attestations by. If omitted, attestations for all
    investment summaries in the contract are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token that indicates the next set of results to retrieve."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of attestations to return in a single call. Minimum value of 1, maximum value of 100."""


class ListContractualInvestmentAttestationsRequestDict(TypedDict):
    contract_arn: str
    investment_summary_id: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
