from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProcurementPortalsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProcurementPortalsError:
    def map(self, status_code: int, content: bytes) -> ListProcurementPortalsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_procurement_portals_error_mapper: Final[
    ErrorMapper[ListProcurementPortalsErrorBody]
] = _ListProcurementPortalsError()
