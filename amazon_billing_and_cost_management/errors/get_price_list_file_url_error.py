from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPriceListFileUrlErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPriceListFileUrlError:
    def map(self, status_code: int, content: bytes) -> GetPriceListFileUrlErrorBody:
        match status_code:
            case 400 | 401 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_price_list_file_url_error_mapper: Final[ErrorMapper[GetPriceListFileUrlErrorBody]] = _GetPriceListFileUrlError()
