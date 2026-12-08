from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteInvoiceUnitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteInvoiceUnitError:
    def map(self, status_code: int, content: bytes) -> DeleteInvoiceUnitErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_invoice_unit_error_mapper: Final[ErrorMapper[DeleteInvoiceUnitErrorBody]] = _DeleteInvoiceUnitError()
