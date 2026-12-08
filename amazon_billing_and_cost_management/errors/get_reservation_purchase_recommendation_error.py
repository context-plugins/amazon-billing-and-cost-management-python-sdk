from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetReservationPurchaseRecommendationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetReservationPurchaseRecommendationError:
    def map(self, status_code: int, content: bytes) -> GetReservationPurchaseRecommendationErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_reservation_purchase_recommendation_error_mapper: Final[
    ErrorMapper[GetReservationPurchaseRecommendationErrorBody]
] = _GetReservationPurchaseRecommendationError()
