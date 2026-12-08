from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.tax_conflict_exception import TaxConflictException
from ..models.tax_internal_server_exception import TaxInternalServerException
from ..models.tax_validation_exception import TaxValidationException

BatchPutTaxRegistrationErrorBody: TypeAlias = (
    TaxValidationException | TaxConflictException | TaxInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchPutTaxRegistrationError:
    def map(self, status_code: int, content: bytes) -> BatchPutTaxRegistrationErrorBody:
        match status_code:
            case 400:
                return decode_json[TaxValidationException](content)
            case 409:
                return decode_json[TaxConflictException](content)
            case 500:
                return decode_json[TaxInternalServerException](content)
            case _:
                return RawError(status_code, content)


batch_put_tax_registration_error_mapper: Final[
    ErrorMapper[BatchPutTaxRegistrationErrorBody]
] = _BatchPutTaxRegistrationError()
