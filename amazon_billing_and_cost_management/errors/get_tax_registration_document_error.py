from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.tax_internal_server_exception import TaxInternalServerException
from ..models.tax_validation_exception import TaxValidationException

GetTaxRegistrationDocumentErrorBody: TypeAlias = TaxValidationException | TaxInternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _GetTaxRegistrationDocumentError:
    def map(self, status_code: int, content: bytes) -> GetTaxRegistrationDocumentErrorBody:
        match status_code:
            case 400:
                return decode_json[TaxValidationException](content)
            case 500:
                return decode_json[TaxInternalServerException](content)
            case _:
                return RawError(status_code, content)


get_tax_registration_document_error_mapper: Final[
    ErrorMapper[GetTaxRegistrationDocumentErrorBody]
] = _GetTaxRegistrationDocumentError()
