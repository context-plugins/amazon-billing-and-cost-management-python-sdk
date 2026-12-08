from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRightsizingRecommendationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRightsizingRecommendationError:
    def map(self, status_code: int, content: bytes) -> GetRightsizingRecommendationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_rightsizing_recommendation_error_mapper: Final[
    ErrorMapper[GetRightsizingRecommendationErrorBody]
] = _GetRightsizingRecommendationError()
