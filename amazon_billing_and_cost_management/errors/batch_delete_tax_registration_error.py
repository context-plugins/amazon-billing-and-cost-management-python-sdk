from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.tax_conflict_exception import TaxConflictException
from ..models.tax_internal_server_exception import TaxInternalServerException
from ..models.tax_validation_exception import TaxValidationException

BatchDeleteTaxRegistrationErrorBody: TypeAlias = (
    TaxValidationException | TaxConflictException | TaxInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _BatchDeleteTaxRegistrationError:
    def map(self, status_code: int, content: bytes) -> BatchDeleteTaxRegistrationErrorBody:
        match status_code:
            case 400:
                return decode_json[TaxValidationException](content)
            case 409:
                return decode_json[TaxConflictException](content)
            case 500:
                return decode_json[TaxInternalServerException](content)
            case _:
                return RawError(status_code, content)


batch_delete_tax_registration_error_mapper: Final[
    ErrorMapper[BatchDeleteTaxRegistrationErrorBody]
] = _BatchDeleteTaxRegistrationError()
