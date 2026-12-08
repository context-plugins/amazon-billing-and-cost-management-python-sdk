from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_expression import BillingExpression, BillingExpressionDict
from .billing_resource_tag import BillingResourceTag, BillingResourceTagDict


class CreateBillingViewRequest(SdkBaseModel):
    name: str
    """The name of the billing view."""

    description: Optional[str] = UNSET
    """The description of the billing view."""

    source_views: list[str] = Field(alias="sourceViews")
    """A list of billing views used as the data source for the custom billing view."""

    data_filter_expression: Optional[BillingExpression] = Field(default=UNSET, alias="dataFilterExpression")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier you specify to ensure idempotency of the request. Idempotency ensures that an
    API request completes no more than one time. If the original request completes successfully, any subsequent retries
    complete successfully without performing any further actions with an idempotent request."""

    resource_tags: Optional[list[BillingResourceTag]] = Field(default=UNSET, alias="resourceTags")
    """A list of key value map specifying tags associated to the billing view being created."""


class CreateBillingViewRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    source_views: list[str]
    data_filter_expression: NotRequired[BillingExpressionDict]
    client_token: NotRequired[str]
    resource_tags: NotRequired[list[BillingResourceTagDict]]
