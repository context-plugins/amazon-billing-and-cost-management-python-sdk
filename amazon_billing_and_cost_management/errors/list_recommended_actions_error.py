from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRecommendedActionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRecommendedActionsError:
    def map(self, status_code: int, content: bytes) -> ListRecommendedActionsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_recommended_actions_error_mapper: Final[
    ErrorMapper[ListRecommendedActionsErrorBody]
] = _ListRecommendedActionsError()
