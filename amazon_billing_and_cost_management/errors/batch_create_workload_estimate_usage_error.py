from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchCreateWorkloadEstimateUsageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchCreateWorkloadEstimateUsageError:
    def map(self, status_code: int, content: bytes) -> BatchCreateWorkloadEstimateUsageErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_create_workload_estimate_usage_error_mapper: Final[
    ErrorMapper[BatchCreateWorkloadEstimateUsageErrorBody]
] = _BatchCreateWorkloadEstimateUsageError()
