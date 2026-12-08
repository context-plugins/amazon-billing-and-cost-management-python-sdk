from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateScheduledReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateScheduledReportError:
    def map(self, status_code: int, content: bytes) -> UpdateScheduledReportErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_scheduled_report_error_mapper: Final[ErrorMapper[UpdateScheduledReportErrorBody]] = _UpdateScheduledReportError()
