from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

StartSavingsPlansPurchaseRecommendationGenerationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _StartSavingsPlansPurchaseRecommendationGenerationError:
    def map(self, status_code: int, content: bytes) -> StartSavingsPlansPurchaseRecommendationGenerationErrorBody:
        match status_code:
            case 400 | 402:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


start_savings_plans_purchase_recommendation_generation_error_mapper: Final[
    ErrorMapper[StartSavingsPlansPurchaseRecommendationGenerationErrorBody]
] = _StartSavingsPlansPurchaseRecommendationGenerationError()
