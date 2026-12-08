from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_expression import BillingExpression, BillingExpressionDict
from .billing_view_health_status import BillingViewHealthStatus, BillingViewHealthStatusDict
from .enums.billing_view_type import BillingViewTypeOrStr


class BillingViewElement(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""

    name: Optional[str] = UNSET
    """The account name of the billing view."""

    description: Optional[str] = UNSET
    """The description of the billing view."""

    billing_view_type: Optional[BillingViewTypeOrStr] = Field(default=UNSET, alias="billingViewType")
    """The type of billing group."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="ownerAccountId")
    """The account owner of the billing view."""

    source_account_id: Optional[str] = Field(default=UNSET, alias="sourceAccountId")
    """The Amazon Web Services account ID that owns the source billing view, if this is a derived billing view."""

    data_filter_expression: Optional[BillingExpression] = Field(default=UNSET, alias="dataFilterExpression")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The time when the billing view was created."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The time when the billing view was last updated."""

    derived_view_count: Optional[int] = Field(default=UNSET, alias="derivedViewCount")
    """The number of billing views that use this billing view as a source."""

    source_view_count: Optional[int] = Field(default=UNSET, alias="sourceViewCount")
    """The number of source views associated with this billing view."""

    view_definition_last_updated_at: Optional[str] = Field(default=UNSET, alias="viewDefinitionLastUpdatedAt")
    """The timestamp of when the billing view definition was last updated."""

    health_status: Optional[BillingViewHealthStatus] = Field(default=UNSET, alias="healthStatus")


class BillingViewElementDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    billing_view_type: NotRequired[BillingViewTypeOrStr]
    owner_account_id: NotRequired[str]
    source_account_id: NotRequired[str]
    data_filter_expression: NotRequired[BillingExpressionDict]
    created_at: NotRequired[str]
    updated_at: NotRequired[str]
    derived_view_count: NotRequired[int]
    source_view_count: NotRequired[int]
    view_definition_last_updated_at: NotRequired[str]
    health_status: NotRequired[BillingViewHealthStatusDict]
