from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .historical_usage_entity import HistoricalUsageEntity, HistoricalUsageEntityDict
from .usage_quantity import UsageQuantity, UsageQuantityDict


class BatchCreateBillScenarioUsageModificationItem(SdkBaseModel):
    service_code: str = Field(alias="serviceCode")
    """The Amazon Web Services service code for this usage modification."""

    usage_type: str = Field(alias="usageType")
    """The type of usage that was modified."""

    operation: str
    """The specific operation associated with this usage modification."""

    location: Optional[str] = UNSET
    """The location associated with this usage modification."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="availabilityZone")
    """The availability zone associated with this usage modification, if applicable."""

    id: Optional[str] = UNSET
    """The unique identifier assigned to the created usage modification."""

    group: Optional[str] = UNSET
    """The group identifier for the created usage modification."""

    usage_account_id: Optional[str] = Field(default=UNSET, alias="usageAccountId")
    """The Amazon Web Services account ID associated with the created usage modification."""

    quantities: Optional[list[UsageQuantity]] = UNSET
    """The modified usage quantities."""

    historical_usage: Optional[HistoricalUsageEntity] = Field(default=UNSET, alias="historicalUsage")
    key: Optional[str] = UNSET
    """The key of the successfully created entry."""


class BatchCreateBillScenarioUsageModificationItemDict(TypedDict):
    service_code: str
    usage_type: str
    operation: str
    location: NotRequired[str]
    availability_zone: NotRequired[str]
    id: NotRequired[str]
    group: NotRequired[str]
    usage_account_id: NotRequired[str]
    quantities: NotRequired[list[UsageQuantityDict]]
    historical_usage: NotRequired[HistoricalUsageEntityDict]
    key: NotRequired[str]
