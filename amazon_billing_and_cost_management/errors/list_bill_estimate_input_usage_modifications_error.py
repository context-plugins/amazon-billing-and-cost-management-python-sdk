from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBillEstimateInputUsageModificationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBillEstimateInputUsageModificationsError:
    def map(self, status_code: int, content: bytes) -> ListBillEstimateInputUsageModificationsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_bill_estimate_input_usage_modifications_error_mapper: Final[
    ErrorMapper[ListBillEstimateInputUsageModificationsErrorBody]
] = _ListBillEstimateInputUsageModificationsError()
