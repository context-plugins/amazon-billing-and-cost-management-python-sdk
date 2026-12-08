from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAccountPlanStateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAccountPlanStateError:
    def map(self, status_code: int, content: bytes) -> GetAccountPlanStateErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_account_plan_state_error_mapper: Final[ErrorMapper[GetAccountPlanStateErrorBody]] = _GetAccountPlanStateError()
