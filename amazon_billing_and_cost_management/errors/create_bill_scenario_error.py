from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateBillScenarioErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateBillScenarioError:
    def map(self, status_code: int, content: bytes) -> CreateBillScenarioErrorBody:
        match status_code:
            case 400 | 402 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_bill_scenario_error_mapper: Final[ErrorMapper[CreateBillScenarioErrorBody]] = _CreateBillScenarioError()
