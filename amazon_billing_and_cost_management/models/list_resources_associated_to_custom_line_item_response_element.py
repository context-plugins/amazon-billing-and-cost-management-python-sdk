from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.relationship import RelationshipOrStr


class ListResourcesAssociatedToCustomLineItemResponseElement(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the associated resource."""

    relationship: Optional[RelationshipOrStr] = Field(default=UNSET, alias="Relationship")
    """The type of relationship between the custom line item and the associated resource."""

    end_billing_period: Optional[str] = Field(default=UNSET, alias="EndBillingPeriod")
    """The end billing period of the associated resource."""


class ListResourcesAssociatedToCustomLineItemResponseElementDict(TypedDict):
    arn: NotRequired[str]
    relationship: NotRequired[RelationshipOrStr]
    end_billing_period: NotRequired[str]
