from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCostAllocationTagsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCostAllocationTagsError:
    def map(self, status_code: int, content: bytes) -> ListCostAllocationTagsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_cost_allocation_tags_error_mapper: Final[
    ErrorMapper[ListCostAllocationTagsErrorBody]
] = _ListCostAllocationTagsError()
