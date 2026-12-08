from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListProcurementPortalSuppliersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListProcurementPortalSuppliersError:
    def map(self, status_code: int, content: bytes) -> ListProcurementPortalSuppliersErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_procurement_portal_suppliers_error_mapper: Final[
    ErrorMapper[ListProcurementPortalSuppliersErrorBody]
] = _ListProcurementPortalSuppliersError()
