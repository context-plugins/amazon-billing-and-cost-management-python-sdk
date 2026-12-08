from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enterprise_support_time_period import EnterpriseSupportTimePeriod, EnterpriseSupportTimePeriodDict
from .service_level_account_usage import ServiceLevelAccountUsage, ServiceLevelAccountUsageDict


class LinkedAccountCharge(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The linked account ID."""

    payer_account_id: str = Field(alias="payerAccountId")
    """The payer account ID that is authorized to view Enterprise Support data for all accounts in its Support
    profile."""

    account_type: Optional[str] = Field(default=UNSET, alias="accountType")
    """The type of account."""

    billable_seconds: int = Field(alias="billableSeconds")
    """The number of billable seconds in the billing period based on when the account was subscribed to Enterprise
    Support."""

    total_seconds: int = Field(alias="totalSeconds")
    """The total number of seconds in the billing period."""

    total_support_eligible_spend: str = Field(alias="totalSupportEligibleSpend")
    """The total support-eligible spend for this account."""

    prorated_total_support_eligible_spend: str = Field(alias="proratedTotalSupportEligibleSpend")
    """The prorated total support-eligible spend based on when the account was subscribed to Enterprise Support."""

    linked_time_periods: Optional[list[EnterpriseSupportTimePeriod]] = Field(default=UNSET, alias="linkedTimePeriods")
    """The time periods during which this account was linked."""

    subscription_time_periods: Optional[list[EnterpriseSupportTimePeriod]] = Field(
        default=UNSET, alias="subscriptionTimePeriods"
    )
    """The subscription time periods for this account."""

    total_support_eligible_reserved_instance_spend: Optional[str] = Field(
        default=UNSET, alias="totalSupportEligibleReservedInstanceSpend"
    )
    """The total support-eligible Reserved Instance spend for this account."""

    total_support_eligible_savings_plan_spend: Optional[str] = Field(
        default=UNSET, alias="totalSupportEligibleSavingsPlanSpend"
    )
    """The total support-eligible Savings Plan spend for this account."""

    support_eligible_spend_by_service: Optional[list[ServiceLevelAccountUsage]] = Field(
        default=UNSET, alias="supportEligibleSpendByService"
    )
    """The support-eligible spend broken down by service."""


class LinkedAccountChargeDict(TypedDict):
    account_id: str
    payer_account_id: str
    account_type: NotRequired[str]
    billable_seconds: int
    total_seconds: int
    total_support_eligible_spend: str
    prorated_total_support_eligible_spend: str
    linked_time_periods: NotRequired[list[EnterpriseSupportTimePeriodDict]]
    subscription_time_periods: NotRequired[list[EnterpriseSupportTimePeriodDict]]
    total_support_eligible_reserved_instance_spend: NotRequired[str]
    total_support_eligible_savings_plan_spend: NotRequired[str]
    support_eligible_spend_by_service: NotRequired[list[ServiceLevelAccountUsageDict]]
