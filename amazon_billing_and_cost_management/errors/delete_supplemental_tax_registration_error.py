from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.tax_conflict_exception import TaxConflictException
from ..models.tax_internal_server_exception import TaxInternalServerException
from ..models.tax_resource_not_found_exception import TaxResourceNotFoundException
from ..models.tax_validation_exception import TaxValidationException

DeleteSupplementalTaxRegistrationErrorBody: TypeAlias = (
    TaxValidationException | TaxResourceNotFoundException | TaxConflictException | TaxInternalServerException | RawError
)


@dataclass(frozen=True, slots=True)
class _DeleteSupplementalTaxRegistrationError:
    def map(self, status_code: int, content: bytes) -> DeleteSupplementalTaxRegistrationErrorBody:
        match status_code:
            case 400:
                return decode_json[TaxValidationException](content)
            case 404:
                return decode_json[TaxResourceNotFoundException](content)
            case 409:
                return decode_json[TaxConflictException](content)
            case 500:
                return decode_json[TaxInternalServerException](content)
            case _:
                return RawError(status_code, content)


delete_supplemental_tax_registration_error_mapper: Final[
    ErrorMapper[DeleteSupplementalTaxRegistrationErrorBody]
] = _DeleteSupplementalTaxRegistrationError()
