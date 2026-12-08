from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListWorkloadEstimateUsageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListWorkloadEstimateUsageError:
    def map(self, status_code: int, content: bytes) -> ListWorkloadEstimateUsageErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_workload_estimate_usage_error_mapper: Final[
    ErrorMapper[ListWorkloadEstimateUsageErrorBody]
] = _ListWorkloadEstimateUsageError()
