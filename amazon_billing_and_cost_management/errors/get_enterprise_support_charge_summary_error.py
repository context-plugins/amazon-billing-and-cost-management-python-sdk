from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetEnterpriseSupportChargeSummaryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetEnterpriseSupportChargeSummaryError:
    def map(self, status_code: int, content: bytes) -> GetEnterpriseSupportChargeSummaryErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_enterprise_support_charge_summary_error_mapper: Final[
    ErrorMapper[GetEnterpriseSupportChargeSummaryErrorBody]
] = _GetEnterpriseSupportChargeSummaryError()
