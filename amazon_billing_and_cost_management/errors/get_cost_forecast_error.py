from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCostForecastErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCostForecastError:
    def map(self, status_code: int, content: bytes) -> GetCostForecastErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_cost_forecast_error_mapper: Final[ErrorMapper[GetCostForecastErrorBody]] = _GetCostForecastError()
