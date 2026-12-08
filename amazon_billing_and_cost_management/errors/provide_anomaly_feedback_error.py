from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ProvideAnomalyFeedbackErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ProvideAnomalyFeedbackError:
    def map(self, status_code: int, content: bytes) -> ProvideAnomalyFeedbackErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


provide_anomaly_feedback_error_mapper: Final[
    ErrorMapper[ProvideAnomalyFeedbackErrorBody]
] = _ProvideAnomalyFeedbackError()
