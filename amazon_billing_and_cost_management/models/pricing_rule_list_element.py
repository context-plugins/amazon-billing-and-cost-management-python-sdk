from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope import ScopeOrStr
from .enums.type_markup import TypeMarkupOrStr
from .tiering import Tiering, TieringDict


class PricingRuleListElement(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of a pricing rule."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) used to uniquely identify a pricing rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The pricing rule description."""

    scope: Optional[ScopeOrStr] = Field(default=UNSET, alias="Scope")
    """The scope of pricing rule that indicates if it is globally applicable, or if it is service-specific."""

    type_: Optional[TypeMarkupOrStr] = Field(default=UNSET, alias="Type")
    """The type of pricing rule."""

    modifier_percentage: Optional[float] = Field(default=UNSET, alias="ModifierPercentage")
    """A percentage modifier applied on the public pricing rates."""

    service: Optional[str] = Field(default=UNSET, alias="Service")
    """If the Scope attribute is SERVICE, this attribute indicates which service the PricingRule is applicable for."""

    associated_pricing_plan_count: Optional[int] = Field(default=UNSET, alias="AssociatedPricingPlanCount")
    """The pricing plans count that this pricing rule is associated with."""

    creation_time: Optional[int] = Field(default=UNSET, alias="CreationTime")
    """The time when the pricing rule was created."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time when the pricing rule was modified."""

    billing_entity: Optional[str] = Field(default=UNSET, alias="BillingEntity")
    """The seller of services provided by Amazon Web Services, their affiliates, or third-party providers selling
    services via Amazon Web Services Marketplace."""

    tiering: Optional[Tiering] = Field(default=UNSET, alias="Tiering")
    usage_type: Optional[str] = Field(default=UNSET, alias="UsageType")
    """Usage type is the unit that each service uses to measure the usage of a specific type of resource. If the Scope
    attribute is set to SKU, this attribute indicates which usage type the PricingRule is modifying. For example,
    USW2-BoxUsage:m2.2xlarge describes an M2 High Memory Double Extra Large instance in the US West (Oregon) Region."""

    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """Operation is the specific Amazon Web Services action covered by this line item. This describes the specific usage
    of the line item. If the Scope attribute is set to SKU, this attribute indicates which operation the PricingRule is
    modifying. For example, a value of RunInstances:0202 indicates the operation of running an Amazon EC2 instance."""


class PricingRuleListElementDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    description: NotRequired[str]
    scope: NotRequired[ScopeOrStr]
    type_: NotRequired[TypeMarkupOrStr]
    modifier_percentage: NotRequired[float]
    service: NotRequired[str]
    associated_pricing_plan_count: NotRequired[int]
    creation_time: NotRequired[int]
    last_modified_time: NotRequired[int]
    billing_entity: NotRequired[str]
    tiering: NotRequired[TieringDict]
    usage_type: NotRequired[str]
    operation: NotRequired[str]
