from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteBudgetActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteBudgetActionError:
    def map(self, status_code: int, content: bytes) -> DeleteBudgetActionErrorBody:
        match status_code:
            case 400 | 403 | 404 | 423 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_budget_action_error_mapper: Final[ErrorMapper[DeleteBudgetActionErrorBody]] = _DeleteBudgetActionError()
