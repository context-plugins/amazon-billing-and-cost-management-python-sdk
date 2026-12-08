from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBillEstimatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBillEstimatesError:
    def map(self, status_code: int, content: bytes) -> ListBillEstimatesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_bill_estimates_error_mapper: Final[ErrorMapper[ListBillEstimatesErrorBody]] = _ListBillEstimatesError()
