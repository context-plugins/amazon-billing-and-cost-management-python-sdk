from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetReservationCoverageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetReservationCoverageError:
    def map(self, status_code: int, content: bytes) -> GetReservationCoverageErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_reservation_coverage_error_mapper: Final[
    ErrorMapper[GetReservationCoverageErrorBody]
] = _GetReservationCoverageError()
