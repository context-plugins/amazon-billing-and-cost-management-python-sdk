from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPreferencesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPreferencesError:
    def map(self, status_code: int, content: bytes) -> GetPreferencesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_preferences_error_mapper: Final[ErrorMapper[GetPreferencesErrorBody]] = _GetPreferencesError()
