from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .historical_usage_entity import HistoricalUsageEntity, HistoricalUsageEntityDict
from .usage_amount import UsageAmount, UsageAmountDict


class BatchCreateBillScenarioUsageModificationEntry(SdkBaseModel):
    service_code: str = Field(alias="serviceCode")
    """The Amazon Web Services service code for this usage modification. This identifies the specific Amazon Web
    Services service to the customer as a unique short abbreviation. For example, AmazonEC2 and AWSKMS."""

    usage_type: str = Field(alias="usageType")
    """Describes the usage details of the usage line item."""

    operation: str
    """The specific operation associated with this usage modification. Describes the specific Amazon Web Services
    operation that this usage line models. For example, RunInstances indicates the operation of an Amazon EC2
    instance."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The Availability Zone that this usage line uses."""

    key: str
    """A unique identifier for this entry in the batch operation. This can be any valid string. This key is useful to
    identify errors associated with any usage entry as any error is returned with this key."""

    group: Optional[str] = UNSET
    """An optional group identifier for the usage modification."""

    usage_account_id: str = Field(alias="usageAccountId")
    """The Amazon Web Services account ID to which this usage will be applied to."""

    amounts: Optional[list[UsageAmount]] = UNSET
    """The amount of usage you want to create for the service use you are modeling."""

    historical_usage: Optional[HistoricalUsageEntity] = Field(default=UNSET, alias="historicalUsage")


class BatchCreateBillScenarioUsageModificationEntryDict(TypedDict):
    service_code: str
    usage_type: str
    operation: str
    availability_zone: NotRequired[str]
    key: str
    group: NotRequired[str]
    usage_account_id: str
    amounts: NotRequired[list[UsageAmountDict]]
    historical_usage: NotRequired[HistoricalUsageEntityDict]
