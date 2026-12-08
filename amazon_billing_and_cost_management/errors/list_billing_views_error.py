from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBillingViewsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBillingViewsError:
    def map(self, status_code: int, content: bytes) -> ListBillingViewsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_billing_views_error_mapper: Final[ErrorMapper[ListBillingViewsErrorBody]] = _ListBillingViewsError()
