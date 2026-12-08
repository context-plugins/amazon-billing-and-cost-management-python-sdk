from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GenerationStatusListSavingsPlansPurchaseRecommendationGenerationRequest(str, Enum):
    """The status of the recommendation generation."""

    SUCCEEDED = "SUCCEEDED"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    __str__ = str.__str__


GenerationStatusListSavingsPlansPurchaseRecommendationGenerationRequestOrStr: TypeAlias = Annotated[
    GenerationStatusListSavingsPlansPurchaseRecommendationGenerationRequest | str,
    open_enum_validator(GenerationStatusListSavingsPlansPurchaseRecommendationGenerationRequest),
]
