from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetProductsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetProductsError:
    def map(self, status_code: int, content: bytes) -> GetProductsErrorBody:
        match status_code:
            case 400 | 401 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_products_error_mapper: Final[ErrorMapper[GetProductsErrorBody]] = _GetProductsError()
