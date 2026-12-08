from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCostAllocationTagBackfillHistoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCostAllocationTagBackfillHistoryError:
    def map(self, status_code: int, content: bytes) -> ListCostAllocationTagBackfillHistoryErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_cost_allocation_tag_backfill_history_error_mapper: Final[
    ErrorMapper[ListCostAllocationTagBackfillHistoryErrorBody]
] = _ListCostAllocationTagBackfillHistoryError()
