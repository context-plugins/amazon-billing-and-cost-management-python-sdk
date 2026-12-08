from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAccountActivitiesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAccountActivitiesError:
    def map(self, status_code: int, content: bytes) -> ListAccountActivitiesErrorBody:
        match status_code:
            case 400 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_account_activities_error_mapper: Final[ErrorMapper[ListAccountActivitiesErrorBody]] = _ListAccountActivitiesError()
