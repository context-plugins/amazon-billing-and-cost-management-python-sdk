from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInvoiceUnitsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInvoiceUnitsError:
    def map(self, status_code: int, content: bytes) -> ListInvoiceUnitsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_invoice_units_error_mapper: Final[ErrorMapper[ListInvoiceUnitsErrorBody]] = _ListInvoiceUnitsError()
