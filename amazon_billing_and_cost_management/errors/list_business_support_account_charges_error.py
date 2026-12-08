from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBusinessSupportAccountChargesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBusinessSupportAccountChargesError:
    def map(self, status_code: int, content: bytes) -> ListBusinessSupportAccountChargesErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_business_support_account_charges_error_mapper: Final[
    ErrorMapper[ListBusinessSupportAccountChargesErrorBody]
] = _ListBusinessSupportAccountChargesError()
