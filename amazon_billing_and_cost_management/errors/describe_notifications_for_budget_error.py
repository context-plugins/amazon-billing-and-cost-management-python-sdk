from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeNotificationsForBudgetErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeNotificationsForBudgetError:
    def map(self, status_code: int, content: bytes) -> DescribeNotificationsForBudgetErrorBody:
        match status_code:
            case 400 | 403 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_notifications_for_budget_error_mapper: Final[
    ErrorMapper[DescribeNotificationsForBudgetErrorBody]
] = _DescribeNotificationsForBudgetError()
