from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateCostCategoryDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateCostCategoryDefinitionError:
    def map(self, status_code: int, content: bytes) -> UpdateCostCategoryDefinitionErrorBody:
        match status_code:
            case 400 | 402 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_cost_category_definition_error_mapper: Final[
    ErrorMapper[UpdateCostCategoryDefinitionErrorBody]
] = _UpdateCostCategoryDefinitionError()
