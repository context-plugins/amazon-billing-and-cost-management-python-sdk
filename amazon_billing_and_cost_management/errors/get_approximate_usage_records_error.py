from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApproximateUsageRecordsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApproximateUsageRecordsError:
    def map(self, status_code: int, content: bytes) -> GetApproximateUsageRecordsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_approximate_usage_records_error_mapper: Final[
    ErrorMapper[GetApproximateUsageRecordsErrorBody]
] = _GetApproximateUsageRecordsError()
