from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCostCategoryDefinition2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCostCategoryDefinition2Error:
    def map(self, status_code: int, content: bytes) -> CreateCostCategoryDefinition2ErrorBody:
        match status_code:
            case 400 | 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_cost_category_definition2_error_mapper: Final[
    ErrorMapper[CreateCostCategoryDefinition2ErrorBody]
] = _CreateCostCategoryDefinition2Error()
