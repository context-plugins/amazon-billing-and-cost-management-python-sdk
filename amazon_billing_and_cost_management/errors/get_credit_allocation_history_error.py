from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCreditAllocationHistoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCreditAllocationHistoryError:
    def map(self, status_code: int, content: bytes) -> GetCreditAllocationHistoryErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_credit_allocation_history_error_mapper: Final[
    ErrorMapper[GetCreditAllocationHistoryErrorBody]
] = _GetCreditAllocationHistoryError()
