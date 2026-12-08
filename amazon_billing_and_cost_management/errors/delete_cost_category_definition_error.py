from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCostCategoryDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCostCategoryDefinitionError:
    def map(self, status_code: int, content: bytes) -> DeleteCostCategoryDefinitionErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_cost_category_definition_error_mapper: Final[
    ErrorMapper[DeleteCostCategoryDefinitionErrorBody]
] = _DeleteCostCategoryDefinitionError()
