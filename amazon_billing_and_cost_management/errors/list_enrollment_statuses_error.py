from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEnrollmentStatusesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEnrollmentStatusesError:
    def map(self, status_code: int, content: bytes) -> ListEnrollmentStatusesErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_enrollment_statuses_error_mapper: Final[
    ErrorMapper[ListEnrollmentStatusesErrorBody]
] = _ListEnrollmentStatusesError()
