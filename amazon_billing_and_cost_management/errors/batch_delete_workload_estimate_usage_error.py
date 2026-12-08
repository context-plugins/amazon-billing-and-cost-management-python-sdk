from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchDeleteWorkloadEstimateUsageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchDeleteWorkloadEstimateUsageError:
    def map(self, status_code: int, content: bytes) -> BatchDeleteWorkloadEstimateUsageErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_delete_workload_estimate_usage_error_mapper: Final[
    ErrorMapper[BatchDeleteWorkloadEstimateUsageErrorBody]
] = _BatchDeleteWorkloadEstimateUsageError()
