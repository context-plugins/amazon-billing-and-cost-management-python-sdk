from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCreditAllocationHistoryRequest(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Amazon Web Services account ID whose allocation history to retrieve. Must be a 12-digit numeric string."""

    credit_id: Optional[int] = Field(default=UNSET, alias="creditId")
    """Filters the result to a single credit. When omitted, returns allocation entries for all credits."""

    start_date: str = Field(alias="startDate")
    """Inclusive start date as Unix epoch seconds. Must be on or before endDate. The range from startDate to endDate
    cannot exceed 24 billing months."""

    end_date: str = Field(alias="endDate")
    """Inclusive end date as Unix epoch seconds."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token from a previous response. Pass the value returned in nextToken to retrieve the next page of
    results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of records to return per page. Range: 1 to 1000. Default: 100."""


class GetCreditAllocationHistoryRequestDict(TypedDict):
    account_id: str
    credit_id: NotRequired[int]
    start_date: str
    end_date: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
