from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListWorkloadEstimatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListWorkloadEstimatesError:
    def map(self, status_code: int, content: bytes) -> ListWorkloadEstimatesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_workload_estimates_error_mapper: Final[ErrorMapper[ListWorkloadEstimatesErrorBody]] = _ListWorkloadEstimatesError()
