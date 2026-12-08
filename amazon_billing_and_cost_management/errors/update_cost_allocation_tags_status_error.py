from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateCostAllocationTagsStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateCostAllocationTagsStatusError:
    def map(self, status_code: int, content: bytes) -> UpdateCostAllocationTagsStatusErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_cost_allocation_tags_status_error_mapper: Final[
    ErrorMapper[UpdateCostAllocationTagsStatusErrorBody]
] = _UpdateCostAllocationTagsStatusError()
