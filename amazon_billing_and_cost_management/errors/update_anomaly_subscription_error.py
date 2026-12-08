from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateAnomalySubscriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateAnomalySubscriptionError:
    def map(self, status_code: int, content: bytes) -> UpdateAnomalySubscriptionErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_anomaly_subscription_error_mapper: Final[
    ErrorMapper[UpdateAnomalySubscriptionErrorBody]
] = _UpdateAnomalySubscriptionError()
