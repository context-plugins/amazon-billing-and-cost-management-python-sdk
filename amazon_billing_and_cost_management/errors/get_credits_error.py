from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCreditsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCreditsError:
    def map(self, status_code: int, content: bytes) -> GetCreditsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_credits_error_mapper: Final[ErrorMapper[GetCreditsErrorBody]] = _GetCreditsError()
