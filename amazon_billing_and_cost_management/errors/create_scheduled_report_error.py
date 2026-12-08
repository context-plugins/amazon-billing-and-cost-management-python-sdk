from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateScheduledReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateScheduledReportError:
    def map(self, status_code: int, content: bytes) -> CreateScheduledReportErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_scheduled_report_error_mapper: Final[ErrorMapper[CreateScheduledReportErrorBody]] = _CreateScheduledReportError()
