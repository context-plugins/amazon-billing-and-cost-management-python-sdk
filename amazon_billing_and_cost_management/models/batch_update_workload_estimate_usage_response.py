from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_update_workload_estimate_usage_error import (
    BatchUpdateWorkloadEstimateUsageError,
    BatchUpdateWorkloadEstimateUsageErrorDict,
)
from .workload_estimate_usage_item import WorkloadEstimateUsageItem, WorkloadEstimateUsageItemDict


class BatchUpdateWorkloadEstimateUsageResponse(SdkBaseModel):
    items: Optional[list[WorkloadEstimateUsageItem]] = UNSET
    """Returns the list of successful usage line items that were updated for a Workload estimate."""

    errors: Optional[list[BatchUpdateWorkloadEstimateUsageError]] = UNSET
    """Returns the list of error reasons and usage line item IDs that could not be updated for the Workload estimate."""


class BatchUpdateWorkloadEstimateUsageResponseDict(TypedDict):
    items: NotRequired[list[WorkloadEstimateUsageItemDict]]
    errors: NotRequired[list[BatchUpdateWorkloadEstimateUsageErrorDict]]
