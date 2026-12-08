from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteWorkloadEstimateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteWorkloadEstimateError:
    def map(self, status_code: int, content: bytes) -> DeleteWorkloadEstimateErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_workload_estimate_error_mapper: Final[
    ErrorMapper[DeleteWorkloadEstimateErrorBody]
] = _DeleteWorkloadEstimateError()
