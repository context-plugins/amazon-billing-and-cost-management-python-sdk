from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutReportDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutReportDefinitionError:
    def map(self, status_code: int, content: bytes) -> PutReportDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_report_definition_error_mapper: Final[ErrorMapper[PutReportDefinitionErrorBody]] = _PutReportDefinitionError()
