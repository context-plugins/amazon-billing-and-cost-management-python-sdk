from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCostCategoryDefinitionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCostCategoryDefinitionError:
    def map(self, status_code: int, content: bytes) -> CreateCostCategoryDefinitionErrorBody:
        match status_code:
            case 400 | 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_cost_category_definition_error_mapper: Final[
    ErrorMapper[CreateCostCategoryDefinitionErrorBody]
] = _CreateCostCategoryDefinitionError()
