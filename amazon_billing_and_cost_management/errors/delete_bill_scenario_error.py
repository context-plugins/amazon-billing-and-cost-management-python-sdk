from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteBillScenarioErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteBillScenarioError:
    def map(self, status_code: int, content: bytes) -> DeleteBillScenarioErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_bill_scenario_error_mapper: Final[ErrorMapper[DeleteBillScenarioErrorBody]] = _DeleteBillScenarioError()
