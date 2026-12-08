from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateAnomalyMonitorErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateAnomalyMonitorError:
    def map(self, status_code: int, content: bytes) -> CreateAnomalyMonitorErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_anomaly_monitor_error_mapper: Final[ErrorMapper[CreateAnomalyMonitorErrorBody]] = _CreateAnomalyMonitorError()
