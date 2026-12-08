from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateEnrollmentStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateEnrollmentStatusError:
    def map(self, status_code: int, content: bytes) -> UpdateEnrollmentStatusErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_enrollment_status_error_mapper: Final[
    ErrorMapper[UpdateEnrollmentStatusErrorBody]
] = _UpdateEnrollmentStatusError()
