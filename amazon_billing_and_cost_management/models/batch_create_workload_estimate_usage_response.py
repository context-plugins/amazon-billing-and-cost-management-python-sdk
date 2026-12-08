from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_workload_estimate_usage_error import (
    BatchCreateWorkloadEstimateUsageError,
    BatchCreateWorkloadEstimateUsageErrorDict,
)
from .batch_create_workload_estimate_usage_item import (
    BatchCreateWorkloadEstimateUsageItem,
    BatchCreateWorkloadEstimateUsageItemDict,
)


class BatchCreateWorkloadEstimateUsageResponse(SdkBaseModel):
    items: Optional[list[BatchCreateWorkloadEstimateUsageItem]] = UNSET
    """Returns the list of successful usage line items that were created for the Workload estimate."""

    errors: Optional[list[BatchCreateWorkloadEstimateUsageError]] = UNSET
    """Returns the list of errors reason and the usage item keys that cannot be created in the Workload estimate."""


class BatchCreateWorkloadEstimateUsageResponseDict(TypedDict):
    items: NotRequired[list[BatchCreateWorkloadEstimateUsageItemDict]]
    errors: NotRequired[list[BatchCreateWorkloadEstimateUsageErrorDict]]
