from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateBillingPreferencesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateBillingPreferencesError:
    def map(self, status_code: int, content: bytes) -> UpdateBillingPreferencesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_billing_preferences_error_mapper: Final[
    ErrorMapper[UpdateBillingPreferencesErrorBody]
] = _UpdateBillingPreferencesError()
