from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteAnomalySubscriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnomalySubscriptionError:
    def map(self, status_code: int, content: bytes) -> DeleteAnomalySubscriptionErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_anomaly_subscription_error_mapper: Final[
    ErrorMapper[DeleteAnomalySubscriptionErrorBody]
] = _DeleteAnomalySubscriptionError()
