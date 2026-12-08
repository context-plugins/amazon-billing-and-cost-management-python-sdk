from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListInvoiceSummariesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListInvoiceSummariesError:
    def map(self, status_code: int, content: bytes) -> ListInvoiceSummariesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_invoice_summaries_error_mapper: Final[ErrorMapper[ListInvoiceSummariesErrorBody]] = _ListInvoiceSummariesError()
