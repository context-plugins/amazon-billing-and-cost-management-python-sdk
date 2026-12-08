from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.savingsplans_validation_exception import SavingsplansValidationException

DescribeSavingsPlansOfferingRatesErrorBody: TypeAlias = (
    SavingsplansValidationException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeSavingsPlansOfferingRatesError:
    def map(self, status_code: int, content: bytes) -> DescribeSavingsPlansOfferingRatesErrorBody:
        match status_code:
            case 400:
                return decode_json[SavingsplansValidationException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_savings_plans_offering_rates_error_mapper: Final[
    ErrorMapper[DescribeSavingsPlansOfferingRatesErrorBody]
] = _DescribeSavingsPlansOfferingRatesError()
