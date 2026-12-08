from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProcurementPortalPreferencesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProcurementPortalPreferencesError:
    def map(self, status_code: int, content: bytes) -> ListProcurementPortalPreferencesErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_procurement_portal_preferences_error_mapper: Final[
    ErrorMapper[ListProcurementPortalPreferencesErrorBody]
] = _ListProcurementPortalPreferencesError()
