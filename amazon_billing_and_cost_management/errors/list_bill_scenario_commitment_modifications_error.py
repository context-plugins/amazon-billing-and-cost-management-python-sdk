from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBillScenarioCommitmentModificationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBillScenarioCommitmentModificationsError:
    def map(self, status_code: int, content: bytes) -> ListBillScenarioCommitmentModificationsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_bill_scenario_commitment_modifications_error_mapper: Final[
    ErrorMapper[ListBillScenarioCommitmentModificationsErrorBody]
] = _ListBillScenarioCommitmentModificationsError()
