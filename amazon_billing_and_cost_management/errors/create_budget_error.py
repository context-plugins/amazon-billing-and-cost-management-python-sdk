from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateBudgetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateBudgetError:
    def map(self, status_code: int, content: bytes) -> CreateBudgetErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 405 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_budget_error_mapper: Final[ErrorMapper[CreateBudgetErrorBody]] = _CreateBudgetError()
