from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBillEstimateInputCommitmentModificationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBillEstimateInputCommitmentModificationsError:
    def map(self, status_code: int, content: bytes) -> ListBillEstimateInputCommitmentModificationsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_bill_estimate_input_commitment_modifications_error_mapper: Final[
    ErrorMapper[ListBillEstimateInputCommitmentModificationsErrorBody]
] = _ListBillEstimateInputCommitmentModificationsError()
