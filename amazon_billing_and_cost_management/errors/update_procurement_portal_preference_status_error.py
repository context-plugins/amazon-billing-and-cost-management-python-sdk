from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateProcurementPortalPreferenceStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateProcurementPortalPreferenceStatusError:
    def map(self, status_code: int, content: bytes) -> UpdateProcurementPortalPreferenceStatusErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_procurement_portal_preference_status_error_mapper: Final[
    ErrorMapper[UpdateProcurementPortalPreferenceStatusErrorBody]
] = _UpdateProcurementPortalPreferenceStatusError()
