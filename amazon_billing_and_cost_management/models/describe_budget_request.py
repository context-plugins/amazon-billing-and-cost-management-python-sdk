from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeBudgetRequest(SdkBaseModel):
    account_id: str = Field(alias="AccountId")
    """The accountId that is associated with the budget that you want a description of."""

    budget_name: str = Field(alias="BudgetName")
    """The name of the budget that you want a description of."""

    show_filter_expression: Optional[bool] = Field(default=UNSET, alias="ShowFilterExpression")
    """Specifies whether the response includes the filter expression associated with the budget. By showing the filter
    expression, you can see detailed filtering logic applied to the budget, such as Amazon Web Services services or tags
    that are being tracked."""


class DescribeBudgetRequestDict(TypedDict):
    account_id: str
    budget_name: str
    show_filter_expression: NotRequired[bool]
