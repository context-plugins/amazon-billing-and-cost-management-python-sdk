from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DynamoDbReservedCapacityConfiguration(SdkBaseModel):
    account_scope: Optional[str] = Field(default=UNSET, alias="accountScope")
    """The account scope for which you want recommendations."""

    service: Optional[str] = UNSET
    """The service for which you want recommendations."""

    term: Optional[str] = UNSET
    """The reserved capacity recommendation term in years."""

    payment_option: Optional[str] = Field(default=UNSET, alias="paymentOption")
    """The payment option for the commitment."""

    reserved_instances_region: Optional[str] = Field(default=UNSET, alias="reservedInstancesRegion")
    """The Amazon Web Services Region of the commitment."""

    upfront_cost: Optional[str] = Field(default=UNSET, alias="upfrontCost")
    """How much purchasing this reserved capacity costs you upfront."""

    monthly_recurring_cost: Optional[str] = Field(default=UNSET, alias="monthlyRecurringCost")
    """How much purchasing this reserved capacity costs you on a monthly basis."""

    number_of_capacity_units_to_purchase: Optional[str] = Field(default=UNSET, alias="numberOfCapacityUnitsToPurchase")
    """The number of reserved capacity units that Amazon Web Services recommends that you purchase."""

    capacity_units: Optional[str] = Field(default=UNSET, alias="capacityUnits")
    """The capacity unit of the recommended reservation."""


class DynamoDbReservedCapacityConfigurationDict(TypedDict):
    account_scope: NotRequired[str]
    service: NotRequired[str]
    term: NotRequired[str]
    payment_option: NotRequired[str]
    reserved_instances_region: NotRequired[str]
    upfront_cost: NotRequired[str]
    monthly_recurring_cost: NotRequired[str]
    number_of_capacity_units_to_purchase: NotRequired[str]
    capacity_units: NotRequired[str]
