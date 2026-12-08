from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.savingsplans_resource_not_found_exception import SavingsplansResourceNotFoundException
from ..models.savingsplans_validation_exception import SavingsplansValidationException

DescribeSavingsPlanRatesErrorBody: TypeAlias = (
    SavingsplansValidationException | SavingsplansResourceNotFoundException | InternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribeSavingsPlanRatesError:
    def map(self, status_code: int, content: bytes) -> DescribeSavingsPlanRatesErrorBody:
        match status_code:
            case 400:
                return decode_json[SavingsplansValidationException](content)
            case 404:
                return decode_json[SavingsplansResourceNotFoundException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


describe_savings_plan_rates_error_mapper: Final[
    ErrorMapper[DescribeSavingsPlanRatesErrorBody]
] = _DescribeSavingsPlanRatesError()
