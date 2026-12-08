from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListSavingsPlansPurchaseRecommendationGenerationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListSavingsPlansPurchaseRecommendationGenerationError:
    def map(self, status_code: int, content: bytes) -> ListSavingsPlansPurchaseRecommendationGenerationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_savings_plans_purchase_recommendation_generation_error_mapper: Final[
    ErrorMapper[ListSavingsPlansPurchaseRecommendationGenerationErrorBody]
] = _ListSavingsPlansPurchaseRecommendationGenerationError()
