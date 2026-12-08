from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSavingsPlansPurchaseRecommendationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSavingsPlansPurchaseRecommendationError:
    def map(self, status_code: int, content: bytes) -> GetSavingsPlansPurchaseRecommendationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_savings_plans_purchase_recommendation_error_mapper: Final[
    ErrorMapper[GetSavingsPlansPurchaseRecommendationErrorBody]
] = _GetSavingsPlansPurchaseRecommendationError()
