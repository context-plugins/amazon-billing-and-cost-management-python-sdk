from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCostComparisonDriversErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCostComparisonDriversError:
    def map(self, status_code: int, content: bytes) -> GetCostComparisonDriversErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_cost_comparison_drivers_error_mapper: Final[
    ErrorMapper[GetCostComparisonDriversErrorBody]
] = _GetCostComparisonDriversError()
