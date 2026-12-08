from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetWorkloadEstimateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetWorkloadEstimateError:
    def map(self, status_code: int, content: bytes) -> GetWorkloadEstimateErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_workload_estimate_error_mapper: Final[ErrorMapper[GetWorkloadEstimateErrorBody]] = _GetWorkloadEstimateError()
