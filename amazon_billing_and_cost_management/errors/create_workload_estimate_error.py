from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateWorkloadEstimateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateWorkloadEstimateError:
    def map(self, status_code: int, content: bytes) -> CreateWorkloadEstimateErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_workload_estimate_error_mapper: Final[
    ErrorMapper[CreateWorkloadEstimateErrorBody]
] = _CreateWorkloadEstimateError()
