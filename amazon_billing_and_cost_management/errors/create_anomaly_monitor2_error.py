from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAnomalyMonitor2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAnomalyMonitor2Error:
    def map(self, status_code: int, content: bytes) -> CreateAnomalyMonitor2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_anomaly_monitor2_error_mapper: Final[ErrorMapper[CreateAnomalyMonitor2ErrorBody]] = _CreateAnomalyMonitor2Error()
