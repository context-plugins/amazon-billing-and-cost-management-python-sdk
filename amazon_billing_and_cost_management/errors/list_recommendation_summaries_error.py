from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRecommendationSummariesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRecommendationSummariesError:
    def map(self, status_code: int, content: bytes) -> ListRecommendationSummariesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_recommendation_summaries_error_mapper: Final[
    ErrorMapper[ListRecommendationSummariesErrorBody]
] = _ListRecommendationSummariesError()
