from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_aws_cost_explorer_service_workload_estimate_usage_api import (
    CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
)
from .enums.status_workload_estimate_usage_item import StatusWorkloadEstimateUsageItemOrStr
from .historical_usage_entity import HistoricalUsageEntity, HistoricalUsageEntityDict
from .workload_estimate_usage_quantity import WorkloadEstimateUsageQuantity, WorkloadEstimateUsageQuantityDict


class WorkloadEstimateUsageItem(SdkBaseModel):
    service_code: str = Field(alias="serviceCode")
    """The Amazon Web Services service code associated with this usage item."""

    usage_type: str = Field(alias="usageType")
    """The type of usage for this item."""

    operation: str
    """The specific operation associated with this usage item."""

    location: Optional[str] = UNSET
    """The location associated with this usage item."""

    id: Optional[str] = UNSET
    """The unique identifier of this usage item."""

    usage_account_id: Optional[str] = Field(default=UNSET, alias="usageAccountId")
    """The Amazon Web Services account ID associated with this usage item."""

    group: Optional[str] = UNSET
    """The group identifier for this usage item."""

    quantity: Optional[WorkloadEstimateUsageQuantity] = UNSET
    cost: Optional[float] = UNSET
    """The estimated cost for this usage item."""

    currency: Optional[CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr] = UNSET
    """The currency of the estimated cost."""

    status: Optional[StatusWorkloadEstimateUsageItemOrStr] = UNSET
    """The current status of this usage item."""

    historical_usage: Optional[HistoricalUsageEntity] = Field(default=UNSET, alias="historicalUsage")


class WorkloadEstimateUsageItemDict(TypedDict):
    service_code: str
    usage_type: str
    operation: str
    location: NotRequired[str]
    id: NotRequired[str]
    usage_account_id: NotRequired[str]
    group: NotRequired[str]
    quantity: NotRequired[WorkloadEstimateUsageQuantityDict]
    cost: NotRequired[float]
    currency: NotRequired[CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr]
    status: NotRequired[StatusWorkloadEstimateUsageItemOrStr]
    historical_usage: NotRequired[HistoricalUsageEntityDict]
