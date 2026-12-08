from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetUsageForecastErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetUsageForecastError:
    def map(self, status_code: int, content: bytes) -> GetUsageForecastErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_usage_forecast_error_mapper: Final[ErrorMapper[GetUsageForecastErrorBody]] = _GetUsageForecastError()
