from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetFreeTierUsageErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetFreeTierUsageError:
    def map(self, status_code: int, content: bytes) -> GetFreeTierUsageErrorBody:
        match status_code:
            case 400 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_free_tier_usage_error_mapper: Final[ErrorMapper[GetFreeTierUsageErrorBody]] = _GetFreeTierUsageError()
