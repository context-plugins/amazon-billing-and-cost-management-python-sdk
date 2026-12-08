from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeBudgetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeBudgetError:
    def map(self, status_code: int, content: bytes) -> DescribeBudgetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_budget_error_mapper: Final[ErrorMapper[DescribeBudgetErrorBody]] = _DescribeBudgetError()
