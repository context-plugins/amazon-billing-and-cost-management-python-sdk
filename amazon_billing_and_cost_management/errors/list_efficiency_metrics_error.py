from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEfficiencyMetricsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEfficiencyMetricsError:
    def map(self, status_code: int, content: bytes) -> ListEfficiencyMetricsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_efficiency_metrics_error_mapper: Final[ErrorMapper[ListEfficiencyMetricsErrorBody]] = _ListEfficiencyMetricsError()
