from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRecommendationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRecommendationsError:
    def map(self, status_code: int, content: bytes) -> ListRecommendationsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_recommendations_error_mapper: Final[ErrorMapper[ListRecommendationsErrorBody]] = _ListRecommendationsError()
