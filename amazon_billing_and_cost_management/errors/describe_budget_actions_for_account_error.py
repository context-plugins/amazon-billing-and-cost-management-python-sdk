from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeBudgetActionsForAccountErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeBudgetActionsForAccountError:
    def map(self, status_code: int, content: bytes) -> DescribeBudgetActionsForAccountErrorBody:
        match status_code:
            case 400 | 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_budget_actions_for_account_error_mapper: Final[
    ErrorMapper[DescribeBudgetActionsForAccountErrorBody]
] = _DescribeBudgetActionsForAccountError()
