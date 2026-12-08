from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSavingsPlansCoverageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSavingsPlansCoverageError:
    def map(self, status_code: int, content: bytes) -> GetSavingsPlansCoverageErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_savings_plans_coverage_error_mapper: Final[
    ErrorMapper[GetSavingsPlansCoverageErrorBody]
] = _GetSavingsPlansCoverageError()
