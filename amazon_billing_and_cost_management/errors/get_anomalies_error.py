from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAnomaliesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAnomaliesError:
    def map(self, status_code: int, content: bytes) -> GetAnomaliesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_anomalies_error_mapper: Final[ErrorMapper[GetAnomaliesErrorBody]] = _GetAnomaliesError()
