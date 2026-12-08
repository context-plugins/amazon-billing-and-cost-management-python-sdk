from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeBudgetActionsForBudgetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeBudgetActionsForBudgetError:
    def map(self, status_code: int, content: bytes) -> DescribeBudgetActionsForBudgetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_budget_actions_for_budget_error_mapper: Final[
    ErrorMapper[DescribeBudgetActionsForBudgetErrorBody]
] = _DescribeBudgetActionsForBudgetError()
