from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BcmPricingCalculatorDataUnavailableExceptionError(SdkBaseModel):
    message: str


class BcmPricingCalculatorDataUnavailableExceptionErrorDict(TypedDict):
    message: str
