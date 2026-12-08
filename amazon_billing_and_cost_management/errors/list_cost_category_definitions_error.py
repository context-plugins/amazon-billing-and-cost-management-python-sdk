from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListCostCategoryDefinitionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListCostCategoryDefinitionsError:
    def map(self, status_code: int, content: bytes) -> ListCostCategoryDefinitionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_cost_category_definitions_error_mapper: Final[
    ErrorMapper[ListCostCategoryDefinitionsErrorBody]
] = _ListCostCategoryDefinitionsError()
