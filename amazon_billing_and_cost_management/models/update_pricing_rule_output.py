from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope_variant_anoapg import ScopeVariantAnoapgOrStr
from .enums.type_discount import TypeDiscountOrStr
from .update_tiering_input import UpdateTieringInput, UpdateTieringInputDict


class UpdatePricingRuleOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the successfully updated pricing rule."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The new name of the pricing rule. The name must be unique to each pricing rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The new description for the pricing rule."""

    scope: Optional[ScopeVariantAnoapgOrStr] = Field(default=UNSET, alias="Scope")
    """The scope of pricing rule that indicates if it's globally applicable, or it's service-specific."""

    type_: Optional[TypeDiscountOrStr] = Field(default=UNSET, alias="Type")
    """The new pricing rule type."""

    modifier_percentage: Optional[float] = Field(default=UNSET, alias="ModifierPercentage")
    """The new modifier to show pricing plan rates as a percentage."""

    service: Optional[str] = Field(default=UNSET, alias="Service")
    """If the Scope attribute is set to SERVICE, the attribute indicates which service the PricingRule is applicable
    for."""

    associated_pricing_plan_count: Optional[int] = Field(default=UNSET, alias="AssociatedPricingPlanCount")
    """The pricing plans count that this pricing rule is associated with."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="LastModifiedTime")
    """The most recent time the pricing rule was modified."""

    billing_entity: Optional[str] = Field(default=UNSET, alias="BillingEntity")
    """The seller of services provided by Amazon Web Services, their affiliates, or third-party providers selling
    services via Amazon Web Services Marketplace."""

    tiering: Optional[UpdateTieringInput] = Field(default=UNSET, alias="Tiering")
    usage_type: Optional[str] = Field(default=UNSET, alias="UsageType")
    """Usage type is the unit that each service uses to measure the usage of a specific type of resource. If the Scope
    attribute is set to SKU, this attribute indicates which usage type the PricingRule is modifying. For example,
    USW2-BoxUsage:m2.2xlarge describes an M2 High Memory Double Extra Large instance in the US West (Oregon) Region."""

    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """Operation refers to the specific Amazon Web Services covered by this line item. This describes the specific usage
    of the line item. If the Scope attribute is set to SKU, this attribute indicates which operation the PricingRule is
    modifying. For example, a value of RunInstances:0202 indicates the operation of running an Amazon EC2 instance."""


class UpdatePricingRuleOutputDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    scope: NotRequired[ScopeVariantAnoapgOrStr]
    type_: NotRequired[TypeDiscountOrStr]
    modifier_percentage: NotRequired[float]
    service: NotRequired[str]
    associated_pricing_plan_count: NotRequired[int]
    last_modified_time: NotRequired[int]
    billing_entity: NotRequired[str]
    tiering: NotRequired[UpdateTieringInputDict]
    usage_type: NotRequired[str]
    operation: NotRequired[str]
