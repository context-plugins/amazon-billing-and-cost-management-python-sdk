from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSourceViewsForBillingViewErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSourceViewsForBillingViewError:
    def map(self, status_code: int, content: bytes) -> ListSourceViewsForBillingViewErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_source_views_for_billing_view_error_mapper: Final[
    ErrorMapper[ListSourceViewsForBillingViewErrorBody]
] = _ListSourceViewsForBillingViewError()
