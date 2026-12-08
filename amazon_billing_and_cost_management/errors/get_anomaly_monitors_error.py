from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAnomalyMonitorsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAnomalyMonitorsError:
    def map(self, status_code: int, content: bytes) -> GetAnomalyMonitorsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_anomaly_monitors_error_mapper: Final[ErrorMapper[GetAnomalyMonitorsErrorBody]] = _GetAnomalyMonitorsError()
