from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateBudgetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateBudgetError:
    def map(self, status_code: int, content: bytes) -> UpdateBudgetErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_budget_error_mapper: Final[ErrorMapper[UpdateBudgetErrorBody]] = _UpdateBudgetError()
