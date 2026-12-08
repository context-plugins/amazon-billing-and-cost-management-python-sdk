from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateBudgetActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateBudgetActionError:
    def map(self, status_code: int, content: bytes) -> UpdateBudgetActionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 423 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_budget_action_error_mapper: Final[ErrorMapper[UpdateBudgetActionErrorBody]] = _UpdateBudgetActionError()
