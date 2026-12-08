from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_delete_workload_estimate_usage_error import (
    BatchDeleteWorkloadEstimateUsageError,
    BatchDeleteWorkloadEstimateUsageErrorDict,
)


class BatchDeleteWorkloadEstimateUsageResponse(SdkBaseModel):
    errors: Optional[list[BatchDeleteWorkloadEstimateUsageError]] = UNSET
    """Returns the list of errors reason and the usage item keys that cannot be deleted from the Workload estimate."""


class BatchDeleteWorkloadEstimateUsageResponseDict(TypedDict):
    errors: NotRequired[list[BatchDeleteWorkloadEstimateUsageErrorDict]]
