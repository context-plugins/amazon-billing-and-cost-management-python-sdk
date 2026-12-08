from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCostAndUsageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCostAndUsageError:
    def map(self, status_code: int, content: bytes) -> GetCostAndUsageErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_cost_and_usage_error_mapper: Final[ErrorMapper[GetCostAndUsageErrorBody]] = _GetCostAndUsageError()
