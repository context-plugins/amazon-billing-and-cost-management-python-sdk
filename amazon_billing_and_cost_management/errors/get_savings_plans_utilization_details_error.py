from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSavingsPlansUtilizationDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSavingsPlansUtilizationDetailsError:
    def map(self, status_code: int, content: bytes) -> GetSavingsPlansUtilizationDetailsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_savings_plans_utilization_details_error_mapper: Final[
    ErrorMapper[GetSavingsPlansUtilizationDetailsErrorBody]
] = _GetSavingsPlansUtilizationDetailsError()
