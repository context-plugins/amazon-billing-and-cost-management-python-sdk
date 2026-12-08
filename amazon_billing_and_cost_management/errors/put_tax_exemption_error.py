from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.access_denied_exception import AccessDeniedException
from ..models.attachment_upload_exception import AttachmentUploadException
from ..models.case_creation_limit_exceeded_exception import CaseCreationLimitExceededException
from ..models.tax_internal_server_exception import TaxInternalServerException
from ..models.tax_resource_not_found_exception import TaxResourceNotFoundException

PutTaxExemptionErrorBody: TypeAlias = (
    AttachmentUploadException
    | AccessDeniedException
    | TaxResourceNotFoundException
    | CaseCreationLimitExceededException
    | TaxInternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _PutTaxExemptionError:
    def map(self, status_code: int, content: bytes) -> PutTaxExemptionErrorBody:
        match status_code:
            case 400:
                return decode_json[AttachmentUploadException](content)
            case 401:
                return decode_json[AccessDeniedException](content)
            case 404:
                return decode_json[TaxResourceNotFoundException](content)
            case 413:
                return decode_json[CaseCreationLimitExceededException](content)
            case 500:
                return decode_json[TaxInternalServerException](content)
            case _:
                return RawError(status_code, content)


put_tax_exemption_error_mapper: Final[ErrorMapper[PutTaxExemptionErrorBody]] = _PutTaxExemptionError()
