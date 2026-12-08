from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .historical_usage_entity import HistoricalUsageEntity, HistoricalUsageEntityDict


class BatchCreateWorkloadEstimateUsageEntry(SdkBaseModel):
    service_code: str = Field(alias="serviceCode")
    """The Amazon Web Services service code for this usage estimate."""

    usage_type: str = Field(alias="usageType")
    """The type of usage being estimated."""

    operation: str
    """The specific operation associated with this usage estimate."""

    key: str
    """A unique identifier for this entry in the batch operation."""

    group: Optional[str] = UNSET
    """An optional group identifier for the usage estimate."""

    usage_account_id: str = Field(alias="usageAccountId")
    """The Amazon Web Services account ID associated with this usage estimate."""

    amount: float
    """The estimated usage amount."""

    historical_usage: Optional[HistoricalUsageEntity] = Field(default=UNSET, alias="historicalUsage")


class BatchCreateWorkloadEstimateUsageEntryDict(TypedDict):
    service_code: str
    usage_type: str
    operation: str
    key: str
    group: NotRequired[str]
    usage_account_id: str
    amount: float
    historical_usage: NotRequired[HistoricalUsageEntityDict]
