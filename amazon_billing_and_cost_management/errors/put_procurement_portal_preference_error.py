from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutProcurementPortalPreferenceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutProcurementPortalPreferenceError:
    def map(self, status_code: int, content: bytes) -> PutProcurementPortalPreferenceErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_procurement_portal_preference_error_mapper: Final[
    ErrorMapper[PutProcurementPortalPreferenceErrorBody]
] = _PutProcurementPortalPreferenceError()
