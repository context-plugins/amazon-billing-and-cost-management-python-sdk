from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateProcurementPortalPreferenceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateProcurementPortalPreferenceError:
    def map(self, status_code: int, content: bytes) -> CreateProcurementPortalPreferenceErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_procurement_portal_preference_error_mapper: Final[
    ErrorMapper[CreateProcurementPortalPreferenceErrorBody]
] = _CreateProcurementPortalPreferenceError()
