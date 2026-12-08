from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_aws_cost_explorer_service_workload_estimate_usage_api import (
    CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
)
from .enums.status_aws_cost_explorer_service_workload_estimate_usage_api import (
    StatusAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr,
)
from .historical_usage_entity import HistoricalUsageEntity, HistoricalUsageEntityDict
from .workload_estimate_usage_quantity import WorkloadEstimateUsageQuantity, WorkloadEstimateUsageQuantityDict


class BatchCreateWorkloadEstimateUsageItem(SdkBaseModel):
    service_code: str = Field(alias="serviceCode")
    """The Amazon Web Services service code for this usage estimate."""

    usage_type: str = Field(alias="usageType")
    """The type of usage that was estimated."""

    operation: str
    """The specific operation associated with this usage estimate."""

    location: Optional[str] = UNSET
    """The location associated with this usage estimate."""

    id: Optional[str] = UNSET
    """The unique identifier assigned to the created usage estimate."""

    usage_account_id: Optional[str] = Field(default=UNSET, alias="usageAccountId")
    """The Amazon Web Services account ID associated with the created usage estimate."""

    group: Optional[str] = UNSET
    """The group identifier for the created usage estimate."""

    quantity: Optional[WorkloadEstimateUsageQuantity] = UNSET
    cost: Optional[float] = UNSET
    """The estimated cost associated with this usage."""

    currency: Optional[CurrencyAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr] = UNSET
    """The currency of the estimated cost."""

    status: Optional[StatusAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr] = UNSET
    """The current status of the created usage estimate."""

    historical_usage: Optional[HistoricalUsageEntity] = Field(default=UNSET, alias="historicalUsage")
    key: Optional[str] = UNSET
    """The key of the successfully created entry."""


class BatchCreateWorkloadEstimateUsageItemDict(TypedDict):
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
    status: NotRequired[StatusAwsCostExplorerServiceWorkloadEstimateUsageApiOrStr]
    historical_usage: NotRequired[HistoricalUsageEntityDict]
    key: NotRequired[str]
