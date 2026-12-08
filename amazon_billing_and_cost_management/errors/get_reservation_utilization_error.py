from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetReservationUtilizationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetReservationUtilizationError:
    def map(self, status_code: int, content: bytes) -> GetReservationUtilizationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_reservation_utilization_error_mapper: Final[
    ErrorMapper[GetReservationUtilizationErrorBody]
] = _GetReservationUtilizationError()
