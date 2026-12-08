from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .create_tiering_input import CreateTieringInput, CreateTieringInputDict
from .enums.scope_variant_anoapg import ScopeVariantAnoapgOrStr
from .enums.type_markup import TypeMarkupOrStr


class CreatePricingRuleRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The pricing rule name. The names must be unique to each pricing rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The pricing rule description."""

    scope: ScopeVariantAnoapgOrStr = Field(alias="Scope")
    """The scope of pricing rule that indicates if it's globally applicable, or it's service-specific."""

    type_: TypeMarkupOrStr = Field(alias="Type")
    """The type of pricing rule."""

    modifier_percentage: Optional[float] = Field(default=UNSET, alias="ModifierPercentage")
    """A percentage modifier that's applied on the public pricing rates. Your entry will be rounded to the nearest 2
    decimal places."""

    service: Optional[str] = Field(default=UNSET, alias="Service")
    """If the Scope attribute is set to SERVICE or SKU, the attribute indicates which service the PricingRule is
    applicable for."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A map that contains tag keys and tag values that are attached to a pricing rule."""

    billing_entity: Optional[str] = Field(default=UNSET, alias="BillingEntity")
    """The seller of services provided by Amazon Web Services, their affiliates, or third-party providers selling
    services via Amazon Web Services Marketplace."""

    tiering: Optional[CreateTieringInput] = Field(default=UNSET, alias="Tiering")
    usage_type: Optional[str] = Field(default=UNSET, alias="UsageType")
    """Usage type is the unit that each service uses to measure the usage of a specific type of resource. If the Scope
    attribute is set to SKU, this attribute indicates which usage type the PricingRule is modifying. For example,
    USW2-BoxUsage:m2.2xlarge describes an M2 High Memory Double Extra Large instance in the US West (Oregon) Region."""

    operation: Optional[str] = Field(default=UNSET, alias="Operation")
    """Operation is the specific Amazon Web Services action covered by this line item. This describes the specific usage
    of the line item. If the Scope attribute is set to SKU, this attribute indicates which operation the PricingRule is
    modifying. For example, a value of RunInstances:0202 indicates the operation of running an Amazon EC2 instance."""


class CreatePricingRuleRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    scope: ScopeVariantAnoapgOrStr
    type_: TypeMarkupOrStr
    modifier_percentage: NotRequired[float]
    service: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    billing_entity: NotRequired[str]
    tiering: NotRequired[CreateTieringInputDict]
    usage_type: NotRequired[str]
    operation: NotRequired[str]
