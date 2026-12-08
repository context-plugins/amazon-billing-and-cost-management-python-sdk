from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetInvoiceProfileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetInvoiceProfileError:
    def map(self, status_code: int, content: bytes) -> BatchGetInvoiceProfileErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_invoice_profile_error_mapper: Final[
    ErrorMapper[BatchGetInvoiceProfileErrorBody]
] = _BatchGetInvoiceProfileError()
