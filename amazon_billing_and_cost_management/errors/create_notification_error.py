from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateNotificationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateNotificationError:
    def map(self, status_code: int, content: bytes) -> CreateNotificationErrorBody:
        match status_code:
            case 400 | 403 | 404 | 405 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_notification_error_mapper: Final[ErrorMapper[CreateNotificationErrorBody]] = _CreateNotificationError()
