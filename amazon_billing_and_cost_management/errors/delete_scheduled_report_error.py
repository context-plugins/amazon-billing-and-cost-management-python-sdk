from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteScheduledReportErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteScheduledReportError:
    def map(self, status_code: int, content: bytes) -> DeleteScheduledReportErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_scheduled_report_error_mapper: Final[ErrorMapper[DeleteScheduledReportErrorBody]] = _DeleteScheduledReportError()
