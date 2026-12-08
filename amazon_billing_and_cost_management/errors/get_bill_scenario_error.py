from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBillScenarioErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBillScenarioError:
    def map(self, status_code: int, content: bytes) -> GetBillScenarioErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_bill_scenario_error_mapper: Final[ErrorMapper[GetBillScenarioErrorBody]] = _GetBillScenarioError()
