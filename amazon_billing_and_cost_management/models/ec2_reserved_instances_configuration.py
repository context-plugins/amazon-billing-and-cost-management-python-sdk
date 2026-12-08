from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2ReservedInstancesConfiguration(SdkBaseModel):
    account_scope: Optional[str] = Field(default=UNSET, alias="accountScope")
    """The account scope for which you want recommendations."""

    service: Optional[str] = UNSET
    """The service for which you want recommendations."""

    term: Optional[str] = UNSET
    """The reserved instances recommendation term in years."""

    payment_option: Optional[str] = Field(default=UNSET, alias="paymentOption")
    """The payment option for the commitment."""

    reserved_instances_region: Optional[str] = Field(default=UNSET, alias="reservedInstancesRegion")
    """The Amazon Web Services Region of the commitment."""

    upfront_cost: Optional[str] = Field(default=UNSET, alias="upfrontCost")
    """How much purchasing this instance costs you upfront."""

    monthly_recurring_cost: Optional[str] = Field(default=UNSET, alias="monthlyRecurringCost")
    """How much purchasing these reserved instances costs you on a monthly basis."""

    normalized_units_to_purchase: Optional[str] = Field(default=UNSET, alias="normalizedUnitsToPurchase")
    """The number of normalized units that Amazon Web Services recommends that you purchase."""

    number_of_instances_to_purchase: Optional[str] = Field(default=UNSET, alias="numberOfInstancesToPurchase")
    """The number of instances that Amazon Web Services recommends that you purchase."""

    offering_class: Optional[str] = Field(default=UNSET, alias="offeringClass")
    """Indicates whether the recommendation is for standard or convertible reservations."""

    instance_family: Optional[str] = Field(default=UNSET, alias="instanceFamily")
    """The instance family of the recommended reservation."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The type of instance that Amazon Web Services recommends."""

    current_generation: Optional[str] = Field(default=UNSET, alias="currentGeneration")
    """Determines whether the recommendation is for a current generation instance."""

    platform: Optional[str] = UNSET
    """The platform of the recommended reservation. The platform is the specific combination of operating system,
    license model, and software on an instance."""

    tenancy: Optional[str] = UNSET
    """Determines whether the recommended reservation is dedicated or shared."""

    size_flex_eligible: Optional[bool] = Field(default=UNSET, alias="sizeFlexEligible")
    """Determines whether the recommendation is size flexible."""


class Ec2ReservedInstancesConfigurationDict(TypedDict):
    account_scope: NotRequired[str]
    service: NotRequired[str]
    term: NotRequired[str]
    payment_option: NotRequired[str]
    reserved_instances_region: NotRequired[str]
    upfront_cost: NotRequired[str]
    monthly_recurring_cost: NotRequired[str]
    normalized_units_to_purchase: NotRequired[str]
    number_of_instances_to_purchase: NotRequired[str]
    offering_class: NotRequired[str]
    instance_family: NotRequired[str]
    instance_type: NotRequired[str]
    current_generation: NotRequired[str]
    platform: NotRequired[str]
    tenancy: NotRequired[str]
    size_flex_eligible: NotRequired[bool]
