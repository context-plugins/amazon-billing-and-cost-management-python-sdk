from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBillScenarioUsageModificationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBillScenarioUsageModificationsError:
    def map(self, status_code: int, content: bytes) -> ListBillScenarioUsageModificationsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_bill_scenario_usage_modifications_error_mapper: Final[
    ErrorMapper[ListBillScenarioUsageModificationsErrorBody]
] = _ListBillScenarioUsageModificationsError()
