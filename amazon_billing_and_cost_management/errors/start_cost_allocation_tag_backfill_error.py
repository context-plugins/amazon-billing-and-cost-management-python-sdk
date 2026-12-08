from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartCostAllocationTagBackfillErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartCostAllocationTagBackfillError:
    def map(self, status_code: int, content: bytes) -> StartCostAllocationTagBackfillErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_cost_allocation_tag_backfill_error_mapper: Final[
    ErrorMapper[StartCostAllocationTagBackfillErrorBody]
] = _StartCostAllocationTagBackfillError()
