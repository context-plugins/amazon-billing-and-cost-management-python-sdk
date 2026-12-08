from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RdsReservedInstancesConfiguration(SdkBaseModel):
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
    """How much purchasing this instance costs you on a monthly basis."""

    normalized_units_to_purchase: Optional[str] = Field(default=UNSET, alias="normalizedUnitsToPurchase")
    """The number of normalized units that Amazon Web Services recommends that you purchase."""

    number_of_instances_to_purchase: Optional[str] = Field(default=UNSET, alias="numberOfInstancesToPurchase")
    """The number of instances that Amazon Web Services recommends that you purchase."""

    instance_family: Optional[str] = Field(default=UNSET, alias="instanceFamily")
    """The instance family of the recommended reservation."""

    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The type of instance that Amazon Web Services recommends."""

    size_flex_eligible: Optional[bool] = Field(default=UNSET, alias="sizeFlexEligible")
    """Determines whether the recommendation is size flexible."""

    current_generation: Optional[str] = Field(default=UNSET, alias="currentGeneration")
    """Determines whether the recommendation is for a current generation instance."""

    license_model: Optional[str] = Field(default=UNSET, alias="licenseModel")
    """The license model that the recommended reservation supports."""

    database_edition: Optional[str] = Field(default=UNSET, alias="databaseEdition")
    """The database edition that the recommended reservation supports."""

    database_engine: Optional[str] = Field(default=UNSET, alias="databaseEngine")
    """The database engine that the recommended reservation supports."""

    deployment_option: Optional[str] = Field(default=UNSET, alias="deploymentOption")
    """Determines whether the recommendation is for a reservation in a single Availability Zone or a reservation with a
    backup in a second Availability Zone."""


class RdsReservedInstancesConfigurationDict(TypedDict):
    account_scope: NotRequired[str]
    service: NotRequired[str]
    term: NotRequired[str]
    payment_option: NotRequired[str]
    reserved_instances_region: NotRequired[str]
    upfront_cost: NotRequired[str]
    monthly_recurring_cost: NotRequired[str]
    normalized_units_to_purchase: NotRequired[str]
    number_of_instances_to_purchase: NotRequired[str]
    instance_family: NotRequired[str]
    instance_type: NotRequired[str]
    size_flex_eligible: NotRequired[bool]
    current_generation: NotRequired[str]
    license_model: NotRequired[str]
    database_edition: NotRequired[str]
    database_engine: NotRequired[str]
    deployment_option: NotRequired[str]
