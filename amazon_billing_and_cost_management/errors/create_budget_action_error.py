from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateBudgetActionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateBudgetActionError:
    def map(self, status_code: int, content: bytes) -> CreateBudgetActionErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 405 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_budget_action_error_mapper: Final[ErrorMapper[CreateBudgetActionErrorBody]] = _CreateBudgetActionError()
