from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyReportDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyReportDefinitionError:
    def map(self, status_code: int, content: bytes) -> ModifyReportDefinitionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_report_definition_error_mapper: Final[
    ErrorMapper[ModifyReportDefinitionErrorBody]
] = _ModifyReportDefinitionError()
