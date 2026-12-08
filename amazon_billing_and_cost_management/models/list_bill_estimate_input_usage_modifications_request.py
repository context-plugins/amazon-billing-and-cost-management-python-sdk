from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_usage_filter_aws_cost_explorer_service_operations_api import (
    ListUsageFilterAwsCostExplorerServiceOperationsApi,
    ListUsageFilterAwsCostExplorerServiceOperationsApiDict,
)


class ListBillEstimateInputUsageModificationsRequest(SdkBaseModel):
    bill_estimate_id: str = Field(alias="billEstimateId")
    """The unique identifier of the bill estimate to list input usage modifications for."""

    filters: Optional[list[ListUsageFilterAwsCostExplorerServiceOperationsApi]] = UNSET
    """Filters to apply to the list of input usage modifications."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page."""


class ListBillEstimateInputUsageModificationsRequestDict(TypedDict):
    bill_estimate_id: str
    filters: NotRequired[list[ListUsageFilterAwsCostExplorerServiceOperationsApiDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
