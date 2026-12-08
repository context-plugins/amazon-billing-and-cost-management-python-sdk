from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCostCategoryDefinitions2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCostCategoryDefinitions2Error:
    def map(self, status_code: int, content: bytes) -> ListCostCategoryDefinitions2ErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_cost_category_definitions2_error_mapper: Final[
    ErrorMapper[ListCostCategoryDefinitions2ErrorBody]
] = _ListCostCategoryDefinitions2Error()
