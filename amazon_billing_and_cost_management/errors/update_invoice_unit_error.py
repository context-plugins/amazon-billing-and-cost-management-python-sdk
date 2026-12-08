from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateInvoiceUnitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateInvoiceUnitError:
    def map(self, status_code: int, content: bytes) -> UpdateInvoiceUnitErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_invoice_unit_error_mapper: Final[ErrorMapper[UpdateInvoiceUnitErrorBody]] = _UpdateInvoiceUnitError()
