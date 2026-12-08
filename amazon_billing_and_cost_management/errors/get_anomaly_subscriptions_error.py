from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetAnomalySubscriptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetAnomalySubscriptionsError:
    def map(self, status_code: int, content: bytes) -> GetAnomalySubscriptionsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_anomaly_subscriptions_error_mapper: Final[
    ErrorMapper[GetAnomalySubscriptionsErrorBody]
] = _GetAnomalySubscriptionsError()
