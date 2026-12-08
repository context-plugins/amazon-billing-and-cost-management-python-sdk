from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

VerifyProcurementPortalValidationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _VerifyProcurementPortalValidationError:
    def map(self, status_code: int, content: bytes) -> VerifyProcurementPortalValidationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


verify_procurement_portal_validation_error_mapper: Final[
    ErrorMapper[VerifyProcurementPortalValidationErrorBody]
] = _VerifyProcurementPortalValidationError()
