from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetSavingsPlanPurchaseRecommendationDetailsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetSavingsPlanPurchaseRecommendationDetailsError:
    def map(self, status_code: int, content: bytes) -> GetSavingsPlanPurchaseRecommendationDetailsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_savings_plan_purchase_recommendation_details_error_mapper: Final[
    ErrorMapper[GetSavingsPlanPurchaseRecommendationDetailsErrorBody]
] = _GetSavingsPlanPurchaseRecommendationDetailsError()
