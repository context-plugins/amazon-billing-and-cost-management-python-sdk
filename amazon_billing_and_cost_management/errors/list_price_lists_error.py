from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPriceListsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPriceListsError:
    def map(self, status_code: int, content: bytes) -> ListPriceListsErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_price_lists_error_mapper: Final[ErrorMapper[ListPriceListsErrorBody]] = _ListPriceListsError()
