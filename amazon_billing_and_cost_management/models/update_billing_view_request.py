from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_expression import BillingExpression, BillingExpressionDict


class UpdateBillingViewRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    name: Optional[str] = UNSET
    """The name of the billing view."""

    description: Optional[str] = UNSET
    """The description of the billing view."""

    data_filter_expression: Optional[BillingExpression] = Field(default=UNSET, alias="dataFilterExpression")


class UpdateBillingViewRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    data_filter_expression: NotRequired[BillingExpressionDict]
