from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeBudgetsRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budgets that you want to describe."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """An integer that represents how many budgets a paginated response contains. The default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that you include in your request to indicate the next set of results that you want to
    retrieve."""

    show_filter_expression: Optional[bool] = Field(default=UNSET, alias="ShowFilterExpression")
    """Specifies whether the response includes the filter expression associated with the budgets. By showing the filter
    expression, you can see detailed filtering logic applied to the budgets, such as Amazon Web Services services or
    tags that are being tracked."""


class DescribeBudgetsRequestDict(TypedDict):
    account_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    show_filter_expression: NotRequired[bool]
