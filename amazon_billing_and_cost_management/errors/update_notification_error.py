from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateNotificationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateNotificationError:
    def map(self, status_code: int, content: bytes) -> UpdateNotificationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_notification_error_mapper: Final[ErrorMapper[UpdateNotificationErrorBody]] = _UpdateNotificationError()
